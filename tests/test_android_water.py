import json
import struct
import unittest
from types import SimpleNamespace

import numpy as np

from app import android_bridge
from app.core.BT3 import agua_BT3
from app.core import mapd


def make_mapd_data():
    data = bytearray(256)
    struct.pack_into("<I", data, 0, mapd.MAGIC)
    struct.pack_into("<2i", data, 8, 0, 256)
    struct.pack_into("<2i", data, 16 + 8 * mapd.LUZ_AGUA, 1, 128)
    struct.pack_into("<5f", data, 128, 0.57, 0.81, 0.03, 1.0, 2000.0)
    data[150] = 1
    data[151:155] = bytes((70, 70, 70, 100))
    data[155:159] = bytes((82, 85, 185, 128))
    return bytes(data)


class WaterContainer:
    def __init__(self, data):
        self.entries = [SimpleNamespace(data=b"") for _ in range(13)]
        self.entries[0].data = make_mapd_data()
        self.entries[12].data = data

    def set_entry(self, index, data):
        self.entries[index].data = data


def make_water_data():
    vertices = np.array([
        [0, 12, 0, 0, 0, 0, 0, 0, 64, 64, 64, 64],
        [100, 12, 0, 0, 1, 0, 0, 0, 64, 64, 64, 64],
        [0, 12, 100, 0, 0, 1, 0, 0, 64, 64, 64, 64],
    ], dtype=np.float32)
    surface = {
        "tex": 0,
        "vel": (0.0, 0.002),
        "flag_a": 0,
        "flag_b": 15,
        "vertices": vertices,
    }
    return agua_BT3.construir([], [surface])


class AndroidWaterBridgeTests(unittest.TestCase):
    def setUp(self):
        self.previous = (
            android_bridge._container,
            android_bridge._format,
            android_bridge._renderer,
            list(android_bridge._water_undo_stack),
        )
        android_bridge._format = "BT3"
        android_bridge._container = WaterContainer(make_water_data())

    def tearDown(self):
        (android_bridge._container, android_bridge._format,
         android_bridge._renderer, previous_undo) = self.previous
        android_bridge._water_undo_stack[:] = previous_undo

    def test_payload_reads_layers_from_original_mdl3_codec(self):
        payload = json.loads(android_bridge.water_editor_payload())
        self.assertTrue(payload["available"])
        self.assertEqual(payload["surfaceCount"], 1)
        self.assertEqual(len(payload["layers"]), 1)
        self.assertEqual(payload["layers"][0]["surfaces"], [0])
        self.assertEqual(payload["layers"][0]["triangles"], 1)

    def test_apply_updates_velocity_brightness_opacity_and_relief(self):
        result = json.loads(android_bridge.water_apply_group(
            0,
            json.dumps({
                "velocity": [0.015, -0.01],
                "brightness": 120,
                "opacity": 96,
                "relief": True,
            }),
        ))
        self.assertTrue(result["available"])
        parsed = agua_BT3.parse(android_bridge._container.entries[12].data)
        surface = parsed.superficies[0]
        self.assertAlmostEqual(surface.vel_u, 0.015, places=5)
        self.assertAlmostEqual(surface.vel_v, -0.01, places=5)
        self.assertTrue(surface.relieve)
        brightness, opacity = agua_BT3.tono(parsed, [0])
        self.assertAlmostEqual(brightness, 120, delta=1)
        self.assertAlmostEqual(opacity, 96, delta=1)

    def test_transform_selected_layer_writes_back_to_mdl3(self):
        class FakeRenderer:
            water_selected = {0}
        android_bridge._renderer = FakeRenderer()
        before = agua_BT3.vertices(
            agua_BT3.parse(android_bridge._container.entries[12].data),
            agua_BT3.parse(android_bridge._container.entries[12].data).superficies[0],
        )[:, :3].copy()
        result = android_bridge.water_transform_selected("move", 5.0, 0.0, 0.0)
        parsed = agua_BT3.parse(android_bridge._container.entries[12].data)
        after = agua_BT3.vertices(parsed, parsed.superficies[0])[:, :3]
        self.assertIn("Desplazamiento aplicada", result)
        np.testing.assert_allclose(after[:, 0], before[:, 0] + 5.0, atol=1e-5)
        np.testing.assert_allclose(after[:, 1:], before[:, 1:], atol=1e-5)

    def test_water_transform_undo_restores_original_mdl3_bytes(self):
        class FakeRenderer:
            water_selected = {0}
        android_bridge._renderer = FakeRenderer()
        original = android_bridge._container.entries[12].data
        android_bridge.water_transform_selected("move", 8.0, 0.0, 0.0)
        self.assertNotEqual(android_bridge._container.entries[12].data, original)
        self.assertIn("deshecha", android_bridge.water_undo_transform())
        self.assertEqual(android_bridge._container.entries[12].data, original)

    def test_property_edit_can_be_undone(self):
        original = android_bridge._container.entries[12].data
        android_bridge.water_apply_group(0, json.dumps({"velocity": [0.04, -0.03]}))
        self.assertNotEqual(android_bridge._container.entries[12].data, original)
        self.assertIn("deshecho", android_bridge.water_undo_transform())
        self.assertEqual(android_bridge._container.entries[12].data, original)

    def test_delete_layer_can_be_undone(self):
        original = android_bridge._container.entries[12].data
        android_bridge.water_delete_group(0)
        self.assertEqual(android_bridge._container.entries[12].data, b"")
        self.assertIn("deshecho", android_bridge.water_undo_transform())
        self.assertEqual(android_bridge._container.entries[12].data, original)

    def test_apply_selected_updates_multiple_layers(self):
        base = agua_BT3.parse(make_water_data())
        first = agua_BT3.desmontar(base)[1][0]
        second = dict(first)
        second["vel"] = (0.0, 0.02)
        second["vertices"] = first["vertices"].copy()
        multi = agua_BT3.construir([], [first, second])
        android_bridge._container.entries[12].data = multi
        class FakeRenderer:
            water_selected = {0, 1}
        android_bridge._renderer = FakeRenderer()
        android_bridge.water_apply_selected(json.dumps({"velocity": [0.025, -0.01]}))
        parsed = agua_BT3.parse(android_bridge._container.entries[12].data)
        self.assertEqual(len(parsed.superficies), 2)
        for surface in parsed.superficies:
            self.assertAlmostEqual(surface.vel_u, 0.025, places=5)
            self.assertAlmostEqual(surface.vel_v, -0.01, places=5)

    def test_delete_selected_layers_can_be_undone(self):
        base = agua_BT3.parse(make_water_data())
        first = agua_BT3.desmontar(base)[1][0]
        second = dict(first)
        second["vel"] = (0.0, 0.02)
        second["vertices"] = first["vertices"].copy()
        original = agua_BT3.construir([], [first, second])
        android_bridge._container.entries[12].data = original
        class FakeRenderer:
            water_selected = {0, 1}
            def set_water_selection(self, indices):
                self.water_selected = set(indices)
        android_bridge._renderer = FakeRenderer()
        android_bridge.water_delete_selected()
        self.assertEqual(android_bridge._container.entries[12].data, b"")
        android_bridge.water_undo_transform()
        self.assertEqual(android_bridge._container.entries[12].data, original)

    def test_transform_rejects_invalid_scale(self):
        class FakeRenderer:
            water_selected = {0}
        android_bridge._renderer = FakeRenderer()
        with self.assertRaises(ValueError):
            android_bridge.water_transform_selected("scale", 0.0, 1.0, 1.0)

    def test_payload_exposes_original_mapd_water_colors(self):
        payload = json.loads(android_bridge.water_editor_payload())
        self.assertEqual(payload["color"]["superficie"], [82, 85, 185, 128])
        self.assertEqual(payload["color"]["relieve"], [70, 70, 70, 100])

    def test_set_color_writes_original_mapd_surface_or_relief_channel(self):
        payload = json.dumps([18, 90, 140, 128])
        result = json.loads(android_bridge.water_set_color("superficie", payload))
        self.assertEqual(result["color"]["superficie"], [18, 90, 140, 128])
        stored = mapd.luz_agua(android_bridge._container.entries[0].data)
        self.assertEqual(stored["superficie"], (18, 90, 140, 128))

    def test_set_color_rejects_invalid_channel_and_rgba(self):
        with self.assertRaises(ValueError):
            android_bridge.water_set_color("unknown", "[1,2,3,4]")
        with self.assertRaises(ValueError):
            android_bridge.water_set_color("relieve", "[1,2,3]")

    def test_direct_selection_in_viewer_updates_renderer_selection(self):
        class FakeRenderer:
            water_selected = set()
            def water_hit_test(self, x, y):
                return 0
            def set_water_selection(self, indices):
                self.water_selected = set(indices)

        renderer = FakeRenderer()
        android_bridge._renderer = renderer
        result = json.loads(android_bridge.water_select_at(120, 240))
        self.assertEqual(result["picked"], 0)
        self.assertEqual(result["selected"], [0])
        self.assertEqual(renderer.water_selected, {0})

    def test_water_selection_can_select_all_invert_and_clear(self):
        class FakeRenderer:
            water_selected = {0}
            def set_water_selection(self, indices):
                self.water_selected = set(indices)
        renderer = FakeRenderer()
        android_bridge._renderer = renderer
        selected = json.loads(android_bridge.water_set_selection("all"))
        self.assertEqual(selected["selected"], [0])
        inverted = json.loads(android_bridge.water_set_selection("invert"))
        self.assertEqual(inverted["selected"], [])
        renderer.water_selected = {0}
        cleared = json.loads(android_bridge.water_set_selection("clear"))
        self.assertEqual(cleared["count"], 0)
        self.assertEqual(renderer.water_selected, set())

    def test_water_selection_rejects_unknown_action(self):
        class FakeRenderer:
            water_selected = set()
            def set_water_selection(self, indices):
                self.water_selected = set(indices)
        android_bridge._renderer = FakeRenderer()
        with self.assertRaises(ValueError):
            android_bridge.water_set_selection("delete")

    def test_delete_last_layer_clears_mdl3_entry(self):
        message = android_bridge.water_delete_group(0)
        self.assertIn("última capa", message)
        self.assertEqual(android_bridge._container.entries[12].data, b"")

    def test_water_editor_is_bt3_only(self):
        android_bridge._format = "TTT"
        with self.assertRaisesRegex(RuntimeError, "exclusivo de BT3"):
            android_bridge.water_editor_payload()


if __name__ == "__main__":
    unittest.main()
