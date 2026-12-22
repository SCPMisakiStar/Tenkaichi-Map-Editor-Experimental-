import json
import unittest
from types import SimpleNamespace

import numpy as np

from app import android_bridge
from app.core.BT3 import agua_BT3


class WaterContainer:
    def __init__(self, data):
        self.entries = [SimpleNamespace(data=b"") for _ in range(13)]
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
        )
        android_bridge._format = "BT3"
        android_bridge._container = WaterContainer(make_water_data())

    def tearDown(self):
        android_bridge._container, android_bridge._format = self.previous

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
