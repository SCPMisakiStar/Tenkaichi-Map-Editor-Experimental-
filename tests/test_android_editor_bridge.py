import unittest
from unittest.mock import patch
from contextlib import ExitStack
import numpy as np
from types import SimpleNamespace

from app import android_bridge


class AndroidEditorBridgeTests(unittest.TestCase):
    def setUp(self):
        self.previous = (
            android_bridge._model,
            android_bridge._format,
            android_bridge._selected_part,
            android_bridge._renderer,
            android_bridge._container,
            android_bridge._entry_index,
            android_bridge._last_path,
            set(android_bridge._selected_parts),
            list(android_bridge._collision_brushes),
            android_bridge._collision_selected,
            set(android_bridge._collision_selected_indices),
            android_bridge._collision_edit_mode,
            android_bridge._collision_target_ex,
            android_bridge._collision_target_flag,
            android_bridge._collision_backup,
            android_bridge._collision_backup_removed_surfaces,
            set(android_bridge._collision_removed_surfaces),
            list(android_bridge._collision_undo_stack), android_bridge._collision_undo_tag, android_bridge._collision_undo_time,
            list(android_bridge._uv_undo_stack),
            list(android_bridge._uv_redo_stack),
            android_bridge._vertex_editor,
            android_bridge._vertex_editor_snap,
        )
        android_bridge._uv_undo_stack.clear()
        android_bridge._uv_redo_stack.clear()
        android_bridge._model = SimpleNamespace(parts=[
            SimpleNamespace(group=1, index=0, tex_index=0),
            SimpleNamespace(group=2, index=1, tex_index=1),
        ], textures=[object(), object()])
        android_bridge._format = "TTT"
        android_bridge._selected_part = 0
        android_bridge._selected_parts = set()
        android_bridge._collision_brushes = []
        android_bridge._collision_selected = -1
        android_bridge._collision_selected_indices = set()
        android_bridge._collision_edit_mode = False
        android_bridge._collision_target_ex = None
        android_bridge._collision_target_flag = 0
        android_bridge._collision_backup = None
        android_bridge._collision_backup_removed_surfaces = None
        android_bridge._collision_removed_surfaces.clear()
        android_bridge._collision_undo_stack = []
        android_bridge._collision_undo_tag = None
        android_bridge._collision_undo_time = 0.0
        self.renderer = SimpleNamespace(
            scene=SimpleNamespace(center=(0, 0, 0), radius=10),
            camera=SimpleNamespace(target=None, distance=1, yaw=0, pitch=0,
                                   orthographic=False),
            initialized=False, show_grid=True, show_collision=True,
            show_textures=True, show_vertex_colors=True, backface_cull=False,
            selected_part_key=(1, 0), hidden_parts=set(),
        )
        self.renderer.set_scene = lambda scene: setattr(self.renderer, "scene", scene)
        self.renderer._upload_lines = lambda: None
        android_bridge._renderer = self.renderer
        android_bridge._lighting_lights = []
        android_bridge._lighting_settings = None
        android_bridge._lighting_motor = None
        android_bridge._lighting_backup = None
        android_bridge._lighting_base_mask = None
        android_bridge._lighting_active = False
        android_bridge._lighting_include_sky = False
        android_bridge._lighting_excluded_parts = set()
        android_bridge._lighting_selected_light = -1

    def tearDown(self):
        (android_bridge._model, android_bridge._format,
         android_bridge._selected_part, android_bridge._renderer,
         android_bridge._container, android_bridge._entry_index,
         android_bridge._last_path, android_bridge._selected_parts,
         android_bridge._collision_brushes, android_bridge._collision_selected,
         android_bridge._collision_selected_indices, android_bridge._collision_edit_mode, android_bridge._collision_target_ex,
         android_bridge._collision_target_flag, android_bridge._collision_backup,
         android_bridge._collision_backup_removed_surfaces, removed_surfaces,
         undo_stack, android_bridge._collision_undo_tag, android_bridge._collision_undo_time,
         uv_undo, uv_redo, android_bridge._vertex_editor,
         android_bridge._vertex_editor_snap) = self.previous
        android_bridge._collision_removed_surfaces.clear()
        android_bridge._collision_removed_surfaces.update(removed_surfaces)
        android_bridge._collision_undo_stack[:] = undo_stack
        android_bridge._uv_undo_stack[:] = uv_undo
        android_bridge._uv_redo_stack[:] = uv_redo


    def test_open_map_resets_selection_and_hidden_parts_for_new_model(self):
        old_model = android_bridge._model
        android_bridge._selected_part = 1
        self.renderer.selected_part_key = (2, 1)
        self.renderer.hidden_parts = {(1, 0), (2, 1)}
        self.renderer.reflection_winding_unsafe = True
        self.renderer.backface_cull = False

        first = SimpleNamespace(group=7, index=3, tex_index=0)
        second = SimpleNamespace(group=8, index=4, tex_index=1)
        new_model = SimpleNamespace(parts=[first, second], textures=[object(), object()])
        new_scene = SimpleNamespace(draws=[object()], indices=[0, 1, 2],
                                    center=(0, 0, 0), radius=5)
        container = object()
        entry = SimpleNamespace(index=6)

        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.formato.abrir",
                return_value=("TTT", container, entry, new_model),
            ))
            stack.enter_context(patch(
                "app.viewer3d.scene.build", return_value=new_scene,
            ))
            status = android_bridge.open_map("/tmp/new-map.pak")

        self.assertIs(android_bridge._model, new_model)
        self.assertIs(android_bridge._container, container)
        self.assertEqual(android_bridge._entry_index, 6)
        self.assertEqual(android_bridge._selected_part, 0)
        self.assertIsNone(self.renderer.selected_part_key)
        self.assertEqual(self.renderer.hidden_parts, set())
        self.assertFalse(self.renderer.reflection_winding_unsafe)
        self.assertIn("Parte 1/2", status)
        self.assertIsNot(android_bridge._model, old_model)

    def test_editor_status_reports_selected_part_and_texture(self):
        status = android_bridge.editor_status()
        self.assertIn("Parte 1/2", status)
        self.assertIn("Grupo 1", status)
        self.assertIn("1/2", status)

    def test_uv_editor_status_reports_selected_part_texture_and_vertex_count(self):
        vertex = SimpleNamespace(offset=20, raw_uv=(32768, 32768), raw_pos=(0, 0, 0))
        strip = SimpleNamespace(vertices=[vertex, vertex])
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(strips=[strip]))
        android_bridge._model = SimpleNamespace(
            parts=[part], textures=[SimpleNamespace(width=128, height=64)],
            data=b"\x00" * 128,
        )
        status = android_bridge.uv_editor_status()
        self.assertIn("UV de parte 1/1", status)
        self.assertIn("1 vértices", status)
        self.assertIn("128×64", status)
        self.assertIn("TTT 16-bit", status)

    def test_ttt_uv_move_uses_texture_pixel_units_and_original_writer(self):
        from app.core import displaylist, bma7
        raw_u = displaylist.unit_to_raw(0.25)
        raw_v = displaylist.unit_to_raw(0.5)
        vertices = [
            SimpleNamespace(offset=24, raw_uv=(raw_u, raw_v), raw_pos=(0, 0, 0)),
            SimpleNamespace(offset=48, raw_uv=(raw_u, raw_v), raw_pos=(1, 0, 0)),
        ]
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=vertices)]))
        android_bridge._model = SimpleNamespace(
            parts=[part], textures=[SimpleNamespace(width=128, height=64)],
            data=b"\x00" * 128,
        )
        edits_seen = []
        def writer(data, edits):
            edits_seen.extend(edits)
            return b"edited-uv"
        with ExitStack() as stack:
            stack.enter_context(patch.object(bma7, "set_vertex_uvs", side_effect=writer))
            stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            result = android_bridge.transform_selected_uv("move", 16, -8)
        self.assertEqual(len(edits_seen), 2)
        self.assertAlmostEqual(displaylist.raw_to_unit(edits_seen[0][1]), 0.375, places=3)
        self.assertAlmostEqual(displaylist.raw_to_unit(edits_seen[0][2]), 0.375, places=2)
        self.assertIn("UV actualizadas en 2 vértices", result)

    def test_bt3_uv_scale_uses_float_writer_and_rejects_invalid_factors(self):
        from app.core.BT3 import bma3_BT3
        vertices = [
            SimpleNamespace(offset=32, raw_uv=(0.25, 0.5), raw_pos=(0, 0, 0)),
            SimpleNamespace(offset=80, raw_uv=(0.75, 0.5), raw_pos=(1, 0, 0)),
        ]
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=vertices)]))
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(
            parts=[part], textures=[SimpleNamespace(width=64, height=64)],
            data=b"\x00" * 128,
        )
        edits_seen = []
        def writer(data, edits):
            edits_seen.extend(edits)
            return b"edited-bt3"
        with ExitStack() as stack:
            stack.enter_context(patch.object(bma3_BT3, "set_vertex_uvs", side_effect=writer))
            stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            android_bridge.transform_selected_uv("scale", 2.0, 1.0)
        self.assertEqual([item[0] for item in edits_seen], [32, 80])
        self.assertAlmostEqual(edits_seen[0][1], 0.0)
        self.assertAlmostEqual(edits_seen[1][1], 1.0)
        with self.assertRaisesRegex(ValueError, "escala UV"):
            android_bridge.transform_selected_uv("scale", 0.0, 1.0)

    def test_uv_transform_rejects_non_finite_values_and_bad_offsets(self):
        from app.core import bma7
        vertex = SimpleNamespace(offset=200, raw_uv=(32768, 32768), raw_pos=(0, 0, 0))
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=[vertex])]))
        android_bridge._model = SimpleNamespace(
            parts=[part], textures=[SimpleNamespace(width=32, height=32)],
            data=b"\x00" * 64,
        )
        with self.assertRaisesRegex(ValueError, "finitos"):
            android_bridge.transform_selected_uv("move", float("nan"), 0)
        with patch.object(bma7, "set_vertex_uvs") as writer:
            with patch.object(android_bridge, "_commit_geometry_edit"):
                with self.assertRaisesRegex(ValueError, "fuera del mapa"):
                    android_bridge.transform_selected_uv("move", 1, 0)
            writer.assert_not_called()

    def test_uv_canvas_payload_contains_texture_points_and_triangle_edges(self):
        import json
        from PIL import Image
        vertices = [
            SimpleNamespace(offset=24, raw_uv=(32768, 32768), raw_pos=(0, 0, 0)),
            SimpleNamespace(offset=48, raw_uv=(33000, 32768), raw_pos=(1, 0, 0)),
            SimpleNamespace(offset=72, raw_uv=(32768, 33000), raw_pos=(0, 1, 0)),
        ]
        strip = SimpleNamespace(vertices=vertices, triangles=lambda: [(0, 1, 2)])
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(strips=[strip]))
        android_bridge._model = SimpleNamespace(
            parts=[part], textures=[SimpleNamespace(width=16, height=8)],
            data=b"\x00" * 128,
        )
        with patch("app.viewer3d.scene._decodificador", return_value=lambda data, texture: (Image.new("RGBA", (16, 8)), None)):
            payload = json.loads(android_bridge.uv_editor_payload())
        self.assertEqual(payload["width"], 16)
        self.assertEqual(payload["height"], 8)
        self.assertEqual(len(payload["points"]), 3)
        self.assertEqual(payload["edges"], [[0, 1], [0, 2], [1, 2]])
        self.assertTrue(payload["image"])
        self.assertEqual(len(payload["groups"]), 3)

    def test_uv_canvas_save_and_undo_use_native_ttt_writer(self):
        from app.core import displaylist, bma7
        vertices = [
            SimpleNamespace(offset=24, raw_uv=(displaylist.unit_to_raw(0.2), displaylist.unit_to_raw(0.3)), raw_pos=(0, 0, 0)),
            SimpleNamespace(offset=48, raw_uv=(displaylist.unit_to_raw(0.7), displaylist.unit_to_raw(0.8)), raw_pos=(1, 0, 0)),
        ]
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(strips=[SimpleNamespace(vertices=vertices)]))
        android_bridge._model = SimpleNamespace(parts=[part], textures=[SimpleNamespace(width=64, height=64)], data=b"\x00" * 128)
        calls = []
        def writer(data, edits):
            calls.append(list(edits))
            return b"edited"
        with ExitStack() as stack:
            stack.enter_context(patch.object(bma7, "set_vertex_uvs", side_effect=writer))
            stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            stack.enter_context(patch.object(android_bridge, "uv_editor_payload", return_value='{"points":[]}'))
            result = android_bridge.set_uv_points_json('[[0.25,0.35],[0.65,0.75]]')
            self.assertEqual(result, '{"points":[]}')
            self.assertEqual(len(calls[0]), 2)
            self.assertAlmostEqual(displaylist.raw_to_unit(calls[0][0][1]), 0.25, places=2)
            android_bridge.uv_editor_undo()
        self.assertEqual(len(calls), 2)
        self.assertAlmostEqual(displaylist.raw_to_unit(calls[1][0][1]), 0.2, places=2)
        self.assertEqual(len(android_bridge._uv_redo_stack), 1)

    def test_bt3_uv_history_keeps_fractional_values(self):
        from app.core.BT3 import bma3_BT3
        vertices = [
            SimpleNamespace(offset=32, raw_uv=(0.125, 0.25), raw_pos=(0, 0, 0)),
            SimpleNamespace(offset=80, raw_uv=(0.875, 0.75), raw_pos=(1, 0, 0)),
        ]
        part = SimpleNamespace(tex_index=0, dl=SimpleNamespace(strips=[SimpleNamespace(vertices=vertices)]))
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(parts=[part], textures=[SimpleNamespace(width=64, height=64)], data=b"\x00" * 128)
        calls = []
        def writer(data, edits):
            calls.append(list(edits))
            return b"edited"
        with ExitStack() as stack:
            stack.enter_context(patch.object(bma3_BT3, "set_vertex_uvs", side_effect=writer))
            stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            stack.enter_context(patch.object(android_bridge, "uv_editor_payload", return_value="payload"))
            android_bridge.set_uv_points_json('[[0.2,0.3],[0.8,0.7]]')
            android_bridge.uv_editor_undo()
        self.assertAlmostEqual(calls[1][0][1], 0.125)
        self.assertAlmostEqual(calls[1][0][2], 0.25)

    def test_selected_texture_info_reports_dimensions_palette_and_users(self):
        android_bridge._model = SimpleNamespace(
            parts=[SimpleNamespace(tex_index=1), SimpleNamespace(tex_index=1),
                   SimpleNamespace(tex_index=0)],
            textures=[object(), SimpleNamespace(width=128, height=64, n_colors=256)],
            data=b"texture-data",
        )
        self.assertEqual(android_bridge.selected_texture_index(), 1)
        info = android_bridge.selected_texture_info()
        self.assertIn("Textura 2", info)
        self.assertIn("128×64", info)
        self.assertIn("256 colores", info)
        self.assertIn("usada por 2 partes", info)


    def test_texture_library_payload_returns_decoded_thumbnails_and_usage(self):
        import base64
        import json
        from PIL import Image
        from app.core import textures as texture_codec
        first = SimpleNamespace(width=16, height=8, n_colors=16, pix_size=64,
                                 pix_off=0, clut_off=64, clut_size=64)
        second = SimpleNamespace(width=32, height=32, n_colors=256, pix_size=1024,
                                  pix_off=128, clut_off=1152, clut_size=1024)
        android_bridge._model = SimpleNamespace(
            textures=[first, second],
            parts=[SimpleNamespace(tex_index=0), SimpleNamespace(tex_index=0),
                   SimpleNamespace(tex_index=1)],
            data=b"x" * 2176,
        )
        with ExitStack() as stack:
            stack.enter_context(patch.object(texture_codec, "check", return_value=[]))
            stack.enter_context(patch.object(
                texture_codec, "decode",
                side_effect=lambda data, texture: (Image.new("RGBA", (texture.width, texture.height)), None),
            ))
            payload = json.loads(android_bridge.texture_library_payload())
        self.assertEqual(payload["format"], "TTT")
        self.assertEqual(len(payload["textures"]), 2)
        self.assertEqual(payload["textures"][0]["users"], 2)
        self.assertEqual(payload["textures"][1]["users"], 1)
        self.assertEqual(payload["textures"][0]["width"], 16)
        self.assertTrue(base64.b64decode(payload["textures"][0]["preview"]))

    def test_assign_existing_texture_to_selected_ttt_parts_uses_native_writer(self):
        from app.core import bma7, compactor
        parts = [
            SimpleNamespace(group=1, index=0, tex_index=0),
            SimpleNamespace(group=2, index=1, tex_index=1),
        ]
        textures = [object(), object(), object()]
        model = SimpleNamespace(parts=parts, textures=textures, data=b"original")
        parsed = SimpleNamespace(parts=[
            SimpleNamespace(group=1, index=0, tex_index=2),
            SimpleNamespace(group=2, index=1, tex_index=2),
        ], textures=textures, data=b"compacted")
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._selected_parts = {0, 1}
        writes = []
        entries = []
        container = SimpleNamespace(set_entry=lambda index, data: entries.append((index, data)))
        android_bridge._container = container
        android_bridge._entry_index = 7
        with ExitStack() as stack:
            stack.enter_context(patch.object(
                bma7, "set_part_texture",
                side_effect=lambda data, part, texture: writes.append((part, texture)) or data + b"x",
            ))
            stack.enter_context(patch.object(bma7, "parse", return_value=parsed))
            stack.enter_context(patch.object(compactor, "compact", return_value=b"compacted"))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.assign_texture_to_selection(2)
        self.assertEqual(writes, [(parts[0], 2), (parts[1], 2)])
        self.assertEqual(entries, [(7, b"compacted")])
        self.assertIs(android_bridge._model, parsed)
        self.assertIn("Textura 3 asignada", result)
        self.assertIn("2 partes actualizados", result)

    def test_assign_existing_texture_to_selected_bt3_subgroups_deduplicates_shared_subgroup(self):
        from app.core.BT3 import bma3_BT3, compactor3_BT3
        subgroup = SimpleNamespace(group=1, index=4)
        parts = [
            SimpleNamespace(group=1, index=0, subgroup=4, tex_index=0),
            SimpleNamespace(group=1, index=1, subgroup=4, tex_index=0),
        ]
        textures = [object(), object()]
        model = SimpleNamespace(parts=parts, textures=textures, subgroups=[subgroup], data=b"original")
        parsed = SimpleNamespace(parts=[
            SimpleNamespace(group=1, index=0, tex_index=1),
            SimpleNamespace(group=1, index=1, tex_index=1),
        ], textures=textures, subgroups=[subgroup], data=b"compacted")
        android_bridge._model = model
        android_bridge._format = "BT3"
        android_bridge._selected_parts = {0, 1}
        writes = []
        entries = []
        android_bridge._container = SimpleNamespace(set_entry=lambda index, data: entries.append((index, data)))
        android_bridge._entry_index = 3
        with ExitStack() as stack:
            stack.enter_context(patch.object(
                bma3_BT3, "set_sub_textura",
                side_effect=lambda data, target, texture: writes.append((target, texture)) or b"written",
            ))
            stack.enter_context(patch.object(bma3_BT3, "parse", return_value=parsed))
            stack.enter_context(patch.object(compactor3_BT3, "compact", return_value=b"compacted"))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.assign_texture_to_selection(1)
        self.assertEqual(writes, [(subgroup, 1)])
        self.assertEqual(entries, [(3, b"compacted")])
        self.assertIn("1 subgrupos actualizados", result)

    def test_assign_existing_texture_rejects_out_of_range_index_without_writing(self):
        android_bridge._container = SimpleNamespace(set_entry=lambda *_: self.fail("must not write"))
        android_bridge._entry_index = 1
        with self.assertRaisesRegex(ValueError, "fuera de rango"):
            android_bridge.assign_texture_to_selection(9)

    def test_replace_selected_texture_validates_and_rebuilds_map(self):
        from app.core import builder, textures as texture_codec
        texture = SimpleNamespace(width=8, height=8, n_colors=16,
                                   pix_size=32, pix_off=0, clut_off=32,
                                   clut_size=64)
        model = SimpleNamespace(parts=[SimpleNamespace(tex_index=0)],
                                textures=[texture], data=b"x" * 96)
        android_bridge._model = model
        android_bridge._container = SimpleNamespace(set_entry=lambda index, data: calls.append((index, data)))
        android_bridge._entry_index = 4
        calls = []
        parsed = SimpleNamespace(parts=model.parts, textures=[texture], data=b"after")
        class FakeImage:
            def convert(self, mode):
                self.mode = mode
                return self
            def close(self):
                pass
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
        with ExitStack() as stack:
            stack.enter_context(patch("PIL.Image.open", return_value=FakeImage()))
            stack.enter_context(patch.object(texture_codec, "check", return_value=[]))
            stack.enter_context(patch.object(builder, "replace_texture", return_value=b"after"))
            stack.enter_context(patch.object(android_bridge, "_parse_map", return_value=parsed))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.replace_selected_texture("/tmp/replacement.png")
        self.assertIs(android_bridge._model, parsed)
        self.assertEqual(calls, [(4, b"after")])
        self.assertIn("Textura 1 reemplazada", result)

    def test_replace_selected_texture_rejects_invalid_texture_ranges(self):
        from app.core import textures as texture_codec
        texture = SimpleNamespace(width=8, height=8, n_colors=16,
                                  pix_size=32, pix_off=0, clut_off=100,
                                  clut_size=64)
        android_bridge._model = SimpleNamespace(
            parts=[SimpleNamespace(tex_index=0)], textures=[texture], data=b"bad")
        android_bridge._container = SimpleNamespace(set_entry=lambda *_: self.fail("must not write"))
        android_bridge._entry_index = 2
        with self.assertRaisesRegex(ValueError, "datos inconsistentes"):
            android_bridge.replace_selected_texture("/tmp/replacement.png")

    def test_texture_settings_validation_matches_native_format_limits(self):
        android_bridge._format = "TTT"
        android_bridge._validate_texture_settings(64, 128, 8)
        with self.assertRaisesRegex(ValueError, "proporción"):
            android_bridge._validate_texture_settings(64, 512, 16)
        with self.assertRaisesRegex(ValueError, "tamaños admitidos"):
            android_bridge._validate_texture_settings(1024, 1024, 256)
        android_bridge._format = "BT3"
        android_bridge._validate_texture_settings(32, 32, 16)
        with self.assertRaisesRegex(ValueError, "BT3 requiere"):
            android_bridge._validate_texture_settings(64, 128, 16)

    def test_edit_texture_at_uses_original_ttt_builder_and_rebuilds_scene(self):
        from app.core import builder, bma7, textures as texture_codec
        texture = SimpleNamespace(width=128, height=128, n_colors=256,
                                   pix_size=16384, pix_off=0, clut_off=16384,
                                   clut_size=1024)
        model = SimpleNamespace(parts=[], textures=[texture], data=b"x" * 17408)
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._container = SimpleNamespace(
            set_entry=lambda index, data: writes.append((index, data)))
        android_bridge._entry_index = 7
        writes = []

        class FakeImage:
            size = (128, 128)
            closed = False
            def resize(self, size, resample):
                self.size = size
                return self
            def close(self):
                self.closed = True

        image = FakeImage()
        parsed = SimpleNamespace(parts=[], textures=[SimpleNamespace(
            width=64, height=128, n_colors=16)], data=b"edited")
        with ExitStack() as stack:
            stack.enter_context(patch.object(texture_codec, "decode", return_value=(image, None)))
            replace = stack.enter_context(patch.object(
                builder, "replace_texture", return_value=b"edited"))
            stack.enter_context(patch.object(bma7, "parse", return_value=parsed))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.edit_texture_at(0, 64, 128, 16)

        replace.assert_called_once_with(model, 0, image, 64, 128, 16)
        self.assertEqual(writes, [(7, b"edited")])
        self.assertIs(android_bridge._model, parsed)
        self.assertTrue(image.closed)
        self.assertIn("64×128 · 16 colores", result)

    def test_edit_ttt_special_texture_uses_atex_builder(self):
        from app.core import atex, textures as texture_codec
        texture = SimpleNamespace(width=128, height=128, n_colors=16)
        image = SimpleNamespace(size=(128, 128), closed=False)
        image.resize = lambda size, resample: setattr(image, "size", size) or image
        image.close = lambda: setattr(image, "closed", True)
        writes = []
        android_bridge._format = "TTT"
        android_bridge._container = SimpleNamespace(
            set_entry=lambda index, data: writes.append((index, data)))
        with ExitStack() as stack:
            stack.enter_context(patch.object(
                android_bridge, "_special_texture_entries",
                return_value=[(19, "Luna", b"source", [texture])]))
            stack.enter_context(patch.object(
                texture_codec, "decode", return_value=(image, None)))
            build = stack.enter_context(patch.object(atex, "build", return_value=b"special-edited"))
            result = android_bridge.edit_special_texture_at(19, 0, 64, 128, 32)
        build.assert_called_once_with(64, 128, 32, image, 0)
        self.assertEqual(writes, [(19, b"special-edited")])
        self.assertTrue(image.closed)
        self.assertIn("64×128 · 32 colores", result)

    def test_edit_ttt_special_texture_enforces_fixed_barrier_size(self):
        texture = SimpleNamespace(width=64, height=64, n_colors=16)
        android_bridge._format = "TTT"
        android_bridge._container = SimpleNamespace(set_entry=lambda *_: self.fail("must not write"))
        with patch.object(android_bridge, "_special_texture_entries",
                          return_value=[(20, "Barrera del mapa", b"source", [texture])]):
            with self.assertRaisesRegex(ValueError, "64×64"):
                android_bridge.edit_special_texture_at(20, 0, 128, 128, 16)

    def test_delete_multiple_ttt_textures_remaps_all_references(self):
        from app.core import builder, bma7
        model = SimpleNamespace(
            parts=[SimpleNamespace(tex_index=i) for i in range(4)],
            textures=[object(), object(), object(), object()],
            data=b"before")
        parsed = SimpleNamespace(
            parts=[SimpleNamespace(tex_index=0), SimpleNamespace(tex_index=0)],
            textures=[object(), object()], data=b"after")
        writes = []
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._container = SimpleNamespace(
            set_entry=lambda index, data: writes.append((index, data)))
        android_bridge._entry_index = 5
        with ExitStack() as stack:
            writer = stack.enter_context(patch.object(
                builder, "set_texture_set", return_value=b"after"))
            stack.enter_context(patch.object(bma7, "parse", return_value=parsed))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.delete_textures("[1, 3]", 0)
        writer.assert_called_once_with(model, [0, 2], {0: 0, 2: 1, 1: 0, 3: 0})
        self.assertEqual(writes, [(5, b"after")])
        self.assertIs(android_bridge._model, parsed)
        self.assertIn("2 texturas eliminadas", result)

    def test_delete_multiple_textures_rejects_removing_every_texture(self):
        android_bridge._model = SimpleNamespace(textures=[object(), object()], parts=[], data=b"map")
        android_bridge._container = SimpleNamespace(set_entry=lambda *_: self.fail("must not write"))
        android_bridge._entry_index = 1
        with self.assertRaisesRegex(ValueError, "al menos una textura"):
            android_bridge.delete_textures([0, 1], 0)

    def test_sky_presets_payload_lists_moments_and_preview(self):
        import base64
        import json
        from PIL import Image
        from app.core import cielos
        with ExitStack() as stack:
            stack.enter_context(patch.object(cielos, "momentos", return_value=["Día"]))
            stack.enter_context(patch.object(cielos, "texturas", return_value=["dia_01.png"]))
            stack.enter_context(patch.object(
                cielos, "imagen", return_value=Image.new("RGBA", (256, 128), (20, 40, 60, 255))))
            payload = json.loads(android_bridge.sky_presets_payload())
        item = payload["moments"][0]["files"][0]
        self.assertEqual(item["file"], "dia_01.png")
        self.assertEqual((item["width"], item["height"]), (256, 128))
        self.assertTrue(base64.b64decode(item["preview"]))

    def test_apply_sky_preset_reuses_native_ttt_texture_builder(self):
        from app.core import bma7, builder, cielos
        texture = SimpleNamespace(width=128, height=128, n_colors=256)
        model = SimpleNamespace(parts=[], textures=[texture], data=b"before")
        image = SimpleNamespace(size=(128, 128), closed=False)
        image.close = lambda: setattr(image, "closed", True)
        parsed = SimpleNamespace(parts=[], textures=[texture], data=b"sky-edited")
        writes = []
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._container = SimpleNamespace(
            set_entry=lambda index, data: writes.append((index, data)))
        android_bridge._entry_index = 3
        with ExitStack() as stack:
            stack.enter_context(patch.object(cielos, "momentos", return_value=["Día"]))
            stack.enter_context(patch.object(cielos, "texturas", return_value=["dia_01.png"]))
            stack.enter_context(patch.object(cielos, "imagen", return_value=image))
            replace = stack.enter_context(patch.object(
                builder, "replace_texture", return_value=b"sky-edited"))
            stack.enter_context(patch.object(bma7, "parse", return_value=parsed))
            stack.enter_context(patch.object(android_bridge, "_build_scene"))
            stack.enter_context(patch.object(android_bridge, "_sync_selection_visuals"))
            result = android_bridge.apply_sky_preset(0, "dia_01.png")
        replace.assert_called_once_with(model, 0, image, 128, 128, 256)
        self.assertEqual(writes, [(3, b"sky-edited")])
        self.assertTrue(image.closed)
        self.assertIn("Preset dia_01.png aplicado", result)

    def test_apply_sky_preset_rejects_files_outside_bundled_library(self):
        from app.core import cielos
        android_bridge._model = SimpleNamespace(textures=[object()], data=b"map")
        android_bridge._container = SimpleNamespace(set_entry=lambda *_: self.fail("must not write"))
        android_bridge._entry_index = 0
        with ExitStack() as stack:
            stack.enter_context(patch.object(cielos, "momentos", return_value=["Día"]))
            stack.enter_context(patch.object(cielos, "texturas", return_value=["dia_01.png"]))
            with self.assertRaisesRegex(ValueError, "no pertenece"):
                android_bridge.apply_sky_preset(0, "../other.png")

    def test_part_selection_wraps_in_both_directions(self):
        self.assertIn("Parte 2/2", android_bridge.select_part(-1))
        self.assertEqual(android_bridge._selected_part, 1)
        self.assertIn("Parte 1/2", android_bridge.select_part(1))
        self.assertEqual(android_bridge._selected_part, 0)

    def test_visual_options_toggle_and_return_state(self):
        self.assertFalse(android_bridge.toggle_textures())
        self.assertFalse(android_bridge.toggle_vertex_colors())
        self.assertFalse(android_bridge.toggle_grid())
        self.assertFalse(android_bridge.toggle_collision())
        self.assertTrue(android_bridge.toggle_culling())
        self.assertEqual(android_bridge.toggle_projection(), "Ortográfica")
        self.assertEqual(android_bridge.toggle_projection(), "Perspectiva")

    def test_touch_bridge_forwards_gestures_to_renderer(self):
        calls = []
        self.renderer.orbit_touch = lambda dx, dy: calls.append(("orbit", dx, dy))
        self.renderer.pan_touch = lambda dx, dy: calls.append(("pan", dx, dy))
        self.renderer.pinch_zoom = lambda delta: calls.append(("zoom", delta))
        android_bridge.orbit_touch(2, 3)
        android_bridge.pan_touch(4, 5)
        android_bridge.pinch_zoom(6)
        self.assertEqual(calls, [("orbit", 2, 3), ("pan", 4, 5), ("zoom", 6)])

    def test_selected_part_visibility_can_be_toggled(self):
        self.renderer.selected_part_key = (1, 0)
        android_bridge._selected_parts = {0}
        self.renderer.hidden_parts = set()
        self.assertIn("ocultas", android_bridge.toggle_selected_visibility())
        self.assertIn((1, 0), self.renderer.hidden_parts)
        self.assertIn("visibles", android_bridge.toggle_selected_visibility())
        self.assertNotIn((1, 0), self.renderer.hidden_parts)

    def test_focus_selected_uses_part_bounds(self):
        draw = SimpleNamespace(part=SimpleNamespace(group=1, index=0),
                               center=(2, 3, 4), radius=5)
        self.renderer.scene = SimpleNamespace(draws=[draw], center=(0, 0, 0), radius=10)
        self.renderer.selected_part_key = (1, 0)
        android_bridge._selected_parts = {0}
        self.assertIn("enfocada", android_bridge.focus_selected())
        self.assertEqual(tuple(self.renderer.camera.target), (2, 3, 4))
        self.assertEqual(self.renderer.camera.distance, 15.0)

    def test_reset_camera_uses_scene_bounds(self):
        self.assertEqual(android_bridge.reset_camera(), "Cámara centrada.")
        self.assertEqual(self.renderer.camera.distance, 28.0)
        self.assertEqual(self.renderer.camera.yaw, -0.9)
        self.assertEqual(self.renderer.camera.pitch, 0.45)

    def test_isolate_selected_hides_every_other_part_and_show_all_restores(self):
        android_bridge._selected_parts = {0}
        self.assertIn("aisladas", android_bridge.isolate_selected())
        self.assertEqual(self.renderer.hidden_parts, {(2, 1)})
        self.assertIn("visibles", android_bridge.show_all_parts())
        self.assertEqual(self.renderer.hidden_parts, set())

    def test_transform_selected_validates_mode_and_uses_geometry_pipeline(self):
        part = SimpleNamespace(group=1, index=0, tex_index=0)
        self.renderer.initialized = False
        android_bridge._model = SimpleNamespace(parts=[part], textures=[object()], data=b"original")
        matrix = np.eye(4)
        with ExitStack() as stack:
            stack.enter_context(patch("app.core.geometry.part_view_points", return_value=np.array([[0., 0., 0.], [2., 2., 2.]])))
            stack.enter_context(patch("app.core.geometry.matrix", return_value=matrix))
            stack.enter_context(patch("app.core.geometry.out_of_range", return_value=False))
            transform = stack.enter_context(patch("app.core.geometry.transform_parts", return_value=(b"edited", 0)))
            commit = stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            result = android_bridge.transform_selected("move", 1, 2, 3)
        self.assertIn("Desplazamiento aplicada", result)
        transform.assert_called_once()
        commit.assert_called_once_with(b"edited")
    def test_align_selected_moves_later_parts_to_first_part_axis_center(self):
        first = SimpleNamespace(group=1, index=0, tex_index=0)
        second = SimpleNamespace(group=2, index=1, tex_index=1)
        android_bridge._model = SimpleNamespace(
            parts=[first, second], textures=[object()], data=b"original"
        )
        android_bridge._selected_parts = {0, 1}
        self.renderer.initialized = False
        points = {
            id(first): np.array([[0., 0., 0.], [2., 2., 2.]]),
            id(second): np.array([[8., 4., 4.], [10., 6., 6.]]),
        }
        matrix = np.eye(4)
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.geometry.part_view_points",
                side_effect=lambda part: points[id(part)],
            ))
            matrices = stack.enter_context(patch(
                "app.core.geometry.matrix", return_value=matrix,
            ))
            stack.enter_context(patch(
                "app.core.geometry.out_of_range", return_value=False,
            ))
            transform = stack.enter_context(patch(
                "app.core.geometry.transform_parts",
                return_value=(b"aligned", 0),
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.align_selected("x")
        self.assertIn("2 partes alineadas", result)
        matrices.assert_called_once()
        transform.assert_called_once_with(b"original", android_bridge._model, [second], matrix)
        commit.assert_called_once_with(b"aligned")

    def test_align_selected_requires_multiple_parts(self):
        android_bridge._selected_parts = {0}
        with self.assertRaisesRegex(RuntimeError, "al menos dos"):
            android_bridge.align_selected("y")

    def test_center_selected_moves_selection_bounds_center_to_origin(self):
        points = np.array([[2., 4., 6.], [6., 8., 10.]])
        with patch("app.core.geometry.part_view_points", return_value=points):
            with patch.object(android_bridge, "transform_selected", return_value="centered") as transform:
                self.assertEqual(android_bridge.center_selected(), "centered")
        transform.assert_called_once_with("move", -4.0, -6.0, -8.0)

    def test_ground_selected_moves_lowest_z_to_zero(self):
        points = np.array([[1., 2., -5.], [3., 4., 7.]])
        with patch("app.core.geometry.part_view_points", return_value=points):
            with patch.object(android_bridge, "transform_selected", return_value="grounded") as transform:
                self.assertEqual(android_bridge.ground_selected(), "grounded")
        transform.assert_called_once_with("move", 0.0, 0.0, 5.0)

    def test_snap_selected_rounds_selection_center_to_grid(self):
        points = np.array([[1., 2., 3.], [5., 6., 7.]])
        with patch("app.core.geometry.part_view_points", return_value=points):
            with patch.object(android_bridge, "transform_selected", return_value="snapped") as transform:
                self.assertEqual(android_bridge.snap_selected(5), "snapped")
        transform.assert_called_once_with("move", 2.0, 1.0, 0.0)

    def test_distribute_selected_spaces_parts_evenly(self):
        parts = [
            SimpleNamespace(group=i, index=i, tex_index=0)
            for i in range(3)
        ]
        android_bridge._model = SimpleNamespace(parts=parts, data=b"original")
        android_bridge._selected_parts = {0, 1, 2}
        point_map = {
            0: np.array([[0., 0., 0.], [2., 2., 2.]]),
            1: np.array([[8., 0., 0.], [10., 2., 2.]]),
            2: np.array([[20., 0., 0.], [22., 2., 2.]]),
        }
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.geometry.part_view_points",
                side_effect=lambda part: point_map[part.index],
            ))
            stack.enter_context(patch(
                "app.core.geometry.points_out_of_range", return_value=False,
            ))
            set_parts = stack.enter_context(patch(
                "app.core.geometry.set_parts", return_value=(b"distributed", 0),
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.distribute_selected("x")
        self.assertIn("3 partes distribuidas", result)
        items = set_parts.call_args.args[2]
        centers = [
            float((points.min(axis=0) + points.max(axis=0))[0] * 0.5)
            for _, points in items
        ]
        self.assertEqual(centers, [1.0, 11.0, 21.0])
        commit.assert_called_once_with(b"distributed")

    def test_distribute_selected_requires_three_parts(self):
        android_bridge._selected_parts = {0, 1}
        with patch("app.core.geometry.part_view_points", return_value=np.array([[0., 0., 0.]])):
            with self.assertRaisesRegex(RuntimeError, "al menos tres"):
                android_bridge.distribute_selected("x")

    def test_reflect_selected_uses_negative_scale_on_requested_axis(self):
        part = SimpleNamespace(group=1, index=0, tex_index=0)
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        android_bridge._selected_parts = {0}
        points = np.array([[0., 0., 0.], [2., 4., 6.]])
        matrix = np.eye(4)
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.geometry.part_view_points", return_value=points,
            ))
            matrix_call = stack.enter_context(patch(
                "app.core.geometry.matrix", return_value=matrix,
            ))
            stack.enter_context(patch(
                "app.core.geometry.out_of_range", return_value=False,
            ))
            transform = stack.enter_context(patch(
                "app.core.geometry.transform_parts",
                return_value=(b"reflected", 0),
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.reflect_selected("y")
        self.assertIn("reflejadas", result)
        self.assertIn("desactivó el descarte", result)
        self.assertFalse(android_bridge._renderer.backface_cull)
        self.assertTrue(android_bridge._renderer.reflection_winding_unsafe)
        self.assertFalse(android_bridge.toggle_culling())
        self.assertEqual(matrix_call.call_args.args[1].tolist(), [1.0, -1.0, 1.0])
        transform.assert_called_once_with(b"original", android_bridge._model, [part], matrix)
        commit.assert_called_once_with(b"reflected")

    def test_edit_selected_vertex_updates_only_requested_vertex(self):
        vertex_a = SimpleNamespace()
        vertex_b = SimpleNamespace()
        part = SimpleNamespace(group=1, index=0, dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=[vertex_a, vertex_b])]
        ))
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        android_bridge._selected_part = 0
        points = np.array([[0., 0., 0.], [1., 1., 1.]])
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.geometry.part_view_points", return_value=points,
            ))
            set_parts = stack.enter_context(patch(
                "app.core.geometry.set_parts", return_value=(b"vertex-edited", 0),
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.edit_selected_vertex(2, 4, 5, 6)
        self.assertIn("Vértice 2 actualizado", result)
        edited_points = set_parts.call_args.args[2][0][1]
        np.testing.assert_array_equal(edited_points, [[0., 0., 0.], [4., 5., 6.]])
        commit.assert_called_once_with(b"vertex-edited")

    def test_edit_selected_vertex_rejects_out_of_range_index(self):
        part = SimpleNamespace(group=1, index=0, dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=[object()])]
        ))
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        with patch("app.core.geometry.part_view_points", return_value=np.array([[0., 0., 0.]])):
            with self.assertRaisesRegex(ValueError, "entre 1 y 1"):
                android_bridge.edit_selected_vertex(2, 0, 0, 0)

    def test_transform_selected_rejects_unknown_mode(self):
        part = SimpleNamespace(group=1, index=0)
        android_bridge._model = SimpleNamespace(parts=[part], textures=[object()], data=b"original")
        with patch("app.core.geometry.part_view_points", return_value=np.array([[0., 0., 0.]])):
            with self.assertRaisesRegex(ValueError, "desconocido"):
                android_bridge.transform_selected("shear", 0, 0, 0)

    def test_duplicate_selected_uses_selected_parts_and_selects_clones(self):
        model = android_bridge._model
        model.data = b"original"
        android_bridge._selected_parts = {0}
        self.renderer.hidden_parts = {(2, 1)}
        with ExitStack() as stack:
            duplicate = stack.enter_context(patch(
                "app.core.duplicate.duplicate_parts",
                return_value=(b"duplicated", [("TTT", 2, 1)]),
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.duplicate_selected()
        duplicate.assert_called_once_with(
            model.data, model, [model.parts[0]], "TTT",
        )
        commit.assert_called_once_with(
            b"duplicated", select_ids={("TTT", 2, 1)},
        )
        self.assertIn("duplicada(s)", result)
        self.assertNotIn((2, 1), self.renderer.hidden_parts)


    def test_gizmo_transform_dispatches_all_nine_axis_mode_combinations(self):
        self.renderer.transform_mode = "move"
        self.renderer.gizmo_hit_test = lambda x, y: self._gizmo_axis
        self.renderer.gizmo_drag_values = (
            lambda axis, start, end: self._gizmo_values
        )
        calls = []
        with patch.object(
            android_bridge, "transform_selected",
            side_effect=lambda mode, x, y, z: (
                calls.append((mode, x, y, z)) or "transformación aplicada"
            ),
        ):
            for mode in ("move", "rotate", "scale"):
                self.renderer.transform_mode = mode
                for axis in range(3):
                    self._gizmo_axis = axis
                    if mode == "move":
                        self._gizmo_values = tuple(
                            2.0 if i == axis else 0.0 for i in range(3)
                        )
                    elif mode == "rotate":
                        self._gizmo_values = tuple(
                            15.0 if i == axis else 0.0 for i in range(3)
                        )
                    else:
                        self._gizmo_values = tuple(
                            1.5 if i == axis else 1.0 for i in range(3)
                        )
                    result = android_bridge.gizmo_transform(10, 20, 30, 40)
                    self.assertIn("Eje " + ("XYZ"[axis]), result)

        self.assertEqual(len(calls), 9)
        self.assertEqual(calls[0], ("move", 2.0, 0.0, 0.0))
        self.assertEqual(calls[1], ("move", 0.0, 2.0, 0.0))
        self.assertEqual(calls[2], ("move", 0.0, 0.0, 2.0))
        self.assertEqual(calls[3], ("rotate", 15.0, 0.0, 0.0))
        self.assertEqual(calls[4], ("rotate", 0.0, 15.0, 0.0))
        self.assertEqual(calls[5], ("rotate", 0.0, 0.0, 15.0))
        self.assertEqual(calls[6], ("scale", 1.5, 1.0, 1.0))
        self.assertEqual(calls[7], ("scale", 1.0, 1.5, 1.0))
        self.assertEqual(calls[8], ("scale", 1.0, 1.0, 1.5))


    def test_rebuilding_edited_scene_preserves_camera_framing(self):
        original_target = np.array([12.0, -4.0, 7.0], dtype=np.float32)
        original_distance = 42.0
        self.renderer.camera.target = original_target.copy()
        self.renderer.camera.distance = original_distance

        def set_scene_and_reset_camera(scene):
            self.renderer.scene = scene
            self.renderer.camera.target = np.asarray(
                scene.center, dtype=np.float32
            )
            self.renderer.camera.distance = float(scene.radius) * 2.8

        self.renderer.set_scene = set_scene_and_reset_camera
        rebuilt = SimpleNamespace(
            draws=[object()], center=(900.0, 800.0, 700.0), radius=500.0
        )
        with patch("app.viewer3d.scene.build", return_value=rebuilt):
            android_bridge._build_scene()

        np.testing.assert_array_equal(
            self.renderer.camera.target, original_target
        )
        self.assertEqual(self.renderer.camera.distance, original_distance)


    def test_clear_collision_uses_format_specific_desktop_writer_and_refreshes_scene(self):
        for fmt in ("TTT", "BT3"):
            with self.subTest(fmt=fmt):
                original = SimpleNamespace(
                    data=b"original-collision-map",
                    parts=[SimpleNamespace(group=1, index=0, tex_index=0)],
                    textures=[],
                )
                parsed = SimpleNamespace(
                    data=b"cleared-map", parts=original.parts, textures=[]
                )
                class Container:
                    def __init__(self):
                        self.entries = []
                    def set_entry(self, index, data):
                        self.entries.append((index, data))
                container = Container()
                android_bridge._model = original
                android_bridge._format = fmt
                android_bridge._container = container
                android_bridge._entry_index = 6
                original_target = np.array([12.0, -4.0, 7.0], dtype=np.float32)
                self.renderer.camera.target = original_target.copy()
                self.renderer.camera.distance = 42.0
                self.renderer.initialized = True
                uploads = []
                self.renderer._upload_lines = lambda: uploads.append(True)
                built = SimpleNamespace(
                    draws=[object()], center=(100.0, 200.0, 300.0), radius=500.0
                )
                def set_scene(scene):
                    self.renderer.scene = scene
                    self.renderer.camera.target = np.asarray(
                        scene.center, dtype=np.float32
                    )
                    self.renderer.camera.distance = scene.radius * 2.8
                self.renderer.set_scene = set_scene
                with ExitStack() as stack:
                    if fmt == "BT3":
                        clear = stack.enter_context(patch(
                            "app.core.BT3.collision_BT3.clear",
                            return_value=b"cleared-map",
                        ))
                        clear_args = original
                    else:
                        clear = stack.enter_context(patch(
                            "app.core.collision.clear",
                            return_value=b"cleared-map",
                        ))
                        clear_args = original.data
                    stack.enter_context(patch.object(
                        android_bridge, "_parse_map", return_value=parsed,
                    ))
                    stack.enter_context(patch(
                        "app.viewer3d.scene.build", return_value=built,
                    ))
                    result = android_bridge.clear_collision()
                clear.assert_called_once_with(clear_args)
                self.assertEqual(container.entries, [(6, b"cleared-map")])
                self.assertIs(android_bridge._model, parsed)
                self.assertIs(self.renderer.scene, built)
                np.testing.assert_array_equal(
                    self.renderer.camera.target, original_target
                )
                self.assertEqual(self.renderer.camera.distance, 42.0)
                self.assertEqual(uploads, [True])
                self.assertIn("Colisión del mapa eliminada", result)

    def test_collision_brush_mode_shapes_transforms_surface_and_selection(self):
        android_bridge._collision_brushes = []
        android_bridge._collision_selected = -1
        android_bridge._collision_edit_mode = False
        android_bridge._collision_target_ex = None
        android_bridge._collision_target_flag = 0
        self.renderer.camera.target = np.array([10., 20., 30.], dtype=np.float32)
        self.assertIn("activo", android_bridge.toggle_collision_edit())
        self.assertIn("Pieza añadida", android_bridge.add_collision_brush("cubo"))
        self.assertEqual(android_bridge.collision_brush_count(), 1)
        self.assertEqual(android_bridge._collision_brushes[0].kind, "cubo")
        android_bridge.transform_collision_brush("move", 2, 3, 4)
        self.assertEqual(android_bridge._collision_brushes[0].pos, [12., 23., 34.])
        android_bridge.transform_collision_brush("scale", 2, 1, 0.5)
        self.assertEqual(android_bridge._collision_brushes[0].size,
                         [200., 100., 50.])
        self.assertIn("Superficie actualizada",
                      android_bridge.set_collision_surface(16))
        self.assertEqual(android_bridge._collision_brushes[0].surface, 16)
        android_bridge.duplicate_collision_brush()
        self.assertEqual(android_bridge.collision_brush_count(), 2)
        self.assertIn("2.", android_bridge.collision_brush_label(1))
        android_bridge.select_collision_brush(0)
        android_bridge.delete_collision_brush()
        self.assertEqual(android_bridge.collision_brush_count(), 1)
        self.assertIsNotNone(self.renderer.selected_collision_brush_lines)

    def test_collision_bake_uses_ttt_writer_and_validates_before_commit(self):
        android_bridge._collision_brushes = []
        android_bridge._collision_selected = -1
        android_bridge._collision_edit_mode = True
        android_bridge._model.data = b"original-map"
        self.renderer.camera.target = np.array([0., 0., 0.], dtype=np.float32)
        android_bridge.add_collision_brush("plano")
        android_bridge._container = SimpleNamespace(
            entries=[], set_entry=lambda index, data:
                android_bridge._container.entries.append((index, data))
        )
        android_bridge._entry_index = 4
        parsed = SimpleNamespace(parts=[], textures=[])
        built = SimpleNamespace(draws=[object()], center=(0, 0, 0), radius=2)
        cells = [{"faces": [0]}]
        verts = [(0., 0., 0.), (1., 0., 0.), (0., 0., 1.)]
        faces = [(0, 1, 2)]
        planes = [(0., 1., 0., 0.)]
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.collision.tolerancia", return_value=0.5,
            ))
            stack.enter_context(patch(
                "app.core.collision.weld", return_value=(verts, faces),
            ))
            stack.enter_context(patch(
                "app.core.collision.filter_faces",
                return_value=(faces, planes),
            ))
            stack.enter_context(patch(
                "app.core.collision.simplify",
                return_value=(faces, planes),
            ))
            stack.enter_context(patch(
                "app.core.collision.grid_from_map", return_value=cells,
            ))
            stack.enter_context(patch(
                "app.core.collision.assign", return_value=(cells, 0),
            ))
            writer = stack.enter_context(patch(
                "app.core.collision.write", return_value=b"edited-map",
            ))
            stack.enter_context(patch.object(
                android_bridge, "_parse_map", return_value=parsed,
            ))
            stack.enter_context(patch(
                "app.viewer3d.scene.build", return_value=built,
            ))
            result = android_bridge.apply_collision_brushes()
        writer.assert_called_once()
        self.assertEqual(android_bridge._container.entries, [(4, b"edited-map")])
        self.assertIs(android_bridge._model, parsed)
        self.assertFalse(android_bridge._collision_edit_mode)
        self.assertIn("Colisión aplicada", result)


    def test_vertex_rgba_paints_selected_vertices_and_commits_ttt_packed_data(self):
        part = SimpleNamespace(group=1, index=0)
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        android_bridge._format = "TTT"
        android_bridge._selected_parts = {0}
        self.renderer.scene = SimpleNamespace()
        with ExitStack() as stack:
            vertices = stack.enter_context(patch(
                "app.core.vpaint.vertices_de", return_value=np.array([2, 4]),
            ))
            write = stack.enter_context(patch(
                "app.core.vpaint.escribir", return_value=[(12, 0xABCD)],
            ))
            codec = stack.enter_context(patch(
                "app.core.bma7.set_vertex_colors", return_value=b"painted",
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.apply_vertex_rgba(12, 34, 56, 78)
        self.assertIn("2 vértices", result)
        vertices.assert_called_once_with(self.renderer.scene, {(1, 0)})
        self.assertEqual(write.call_args.args[1].tolist(), [2, 4])
        self.assertEqual(write.call_args.args[3], 78)
        codec.assert_called_once_with(b"original", [(12, 0xABCD)])
        commit.assert_called_once_with(b"painted")

    def test_vertex_rgba_rejects_channels_outside_byte_range(self):
        android_bridge._model = SimpleNamespace(parts=[SimpleNamespace(group=1, index=0)])
        android_bridge._renderer.scene = SimpleNamespace()
        android_bridge._selected_parts = {0}
        with self.assertRaisesRegex(ValueError, "entre 0 y 255"):
            android_bridge.apply_vertex_rgba(256, 0, 0, 255)

    def test_vertex_rgba_bt3_does_not_claim_alpha_is_stored(self):
        part = SimpleNamespace(group=1, index=0)
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        android_bridge._format = "BT3"
        android_bridge._selected_parts = {0}
        self.renderer.scene = SimpleNamespace()
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.vpaint.vertices_de", return_value=np.array([0]),
            ))
            stack.enter_context(patch(
                "app.core.vpaint.escribir", return_value=[(8, (0.1, 0.2, 0.3))],
            ))
            stack.enter_context(patch(
                "app.core.BT3.bma3_BT3.set_vertex_colors", return_value=b"painted",
            ))
            stack.enter_context(patch.object(android_bridge, "_commit_geometry_edit"))
            result = android_bridge.apply_vertex_rgba(10, 20, 30, 100)
        self.assertIn("BT3 conserva RGB", result)

    def test_paint_brush_configuration_validates_original_ranges_and_modes(self):
        result = android_bridge.configure_paint_brush(
            20, 40, 60, 120, 75, "aclarar", True, 35, False, True
        )
        self.assertIn("radio 120px", result)
        self.assertEqual(android_bridge._paint_color, (31, 47, 63))
        self.assertEqual(android_bridge._paint_radius, 120)
        self.assertEqual(android_bridge._paint_force, 0.75)
        self.assertEqual(android_bridge._paint_mode, "aclarar")
        self.assertTrue(android_bridge._paint_paint_opacity)
        self.assertEqual(android_bridge._paint_opacity, 35)
        self.assertFalse(android_bridge._paint_only_facing)
        self.assertTrue(android_bridge._paint_only_selection)
        with self.assertRaisesRegex(ValueError, "radio"):
            android_bridge.configure_paint_brush(0, 0, 0, 5)
        with self.assertRaisesRegex(ValueError, "Modo de mezcla"):
            android_bridge.configure_paint_brush(0, 0, 0, mode="multiply")

    def test_paint_stroke_uses_desktop_brush_pipeline_and_commits_once(self):
        part = SimpleNamespace(group=1, index=0)
        draw = SimpleNamespace(part=part, vert_start=0, vert_count=2)
        vertices = np.zeros((2, 9), dtype=np.float32)
        vertices[:, 5:8] = 0.5
        vertices[:, 8] = 1.0
        scene = SimpleNamespace(
            vertices=vertices, draws=[draw], radius=10,
            indices=np.array([0, 1, 0], dtype=np.uint32),
        )
        self.renderer.scene = scene
        self.renderer.width = 100
        self.renderer.height = 100
        self.renderer.initialized = False
        self.renderer.camera = SimpleNamespace(
            view_projection=lambda *args: np.eye(4, dtype=np.float32),
            eye=lambda: np.array([0., 0., 10.], dtype=np.float32),
            distance=10., fov=50., orthographic=False,
        )
        android_bridge._model = SimpleNamespace(
            parts=[part], data=b"original-map"
        )
        android_bridge._format = "TTT"
        android_bridge._selected_parts = {0}
        android_bridge._paint_buffer = None
        android_bridge._paint_vertex_count = 0
        android_bridge.configure_paint_brush(
            255, 0, 0, radius=60, force=100,
            mode="mezclar", only_facing=False, only_selection=True,
        )
        fake_indices = np.array([0, 1], dtype=np.int64)
        fake_weights = np.array([1., 0.5], dtype=np.float32)
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.viewer3d.picking.pick",
                return_value=(draw, 10., np.array([0., 0., 0.])),
            ))
            mask = stack.enter_context(patch(
                "app.core.vpaint.mascara", return_value=np.array([True, True]),
            ))
            brush = stack.enter_context(patch(
                "app.core.vpaint.pincel",
                return_value=(fake_indices, fake_weights),
            ))
            write = stack.enter_context(patch(
                "app.core.vpaint.escribir",
                return_value=[(4, 0xABCD), (8, 0x1234)],
            ))
            dump = stack.enter_context(patch("app.core.vpaint.volcar"))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            first = android_bridge.paint_stroke(50, 50, True)
            self.assertEqual(first, "")
            result = android_bridge.end_paint_stroke()
        self.assertIn("2 vértices", result)
        mask.assert_called_once_with(scene, [draw])
        brush.assert_called_once()
        self.assertEqual(brush.call_args.args[1].tolist(), [True, True])
        self.assertEqual(brush.call_args.args[2].tolist(), [0., 0., 0.])
        self.assertEqual(brush.call_args.args[5], False)
        write.assert_called_once()
        dump.assert_called_once()
        commit.assert_called_once_with(b"original-map")

    def test_paint_stroke_rejects_selection_limit_without_selection(self):
        android_bridge._model = SimpleNamespace(
            parts=[SimpleNamespace(group=1, index=0)], data=b"map"
        )
        self.renderer.scene = SimpleNamespace(draws=[], radius=10)
        android_bridge._selected_parts = set()
        android_bridge._paint_buffer = None
        android_bridge.configure_paint_brush(
            143, 143, 143, only_selection=True
        )
        self.assertIn("Selecciona partes", android_bridge.paint_stroke(10, 10, True))
        self.assertIn("no tocó ningún vértice", android_bridge.end_paint_stroke())

    def test_end_paint_stroke_does_not_commit_empty_stroke(self):
        android_bridge._paint_buffer = bytearray(b"unchanged")
        android_bridge._paint_vertex_count = 0
        with patch.object(android_bridge, "_commit_geometry_edit") as commit:
            result = android_bridge.end_paint_stroke()
        self.assertIn("no tocó", result)
        commit.assert_not_called()


    def test_lighting_preview_uses_motor_and_cancel_restores_original_colors(self):
        scene = SimpleNamespace(
            vertices=np.zeros((3, 9), dtype=np.float32),
            draws=[], center=np.zeros(3), radius=10,
            focus_center=np.zeros(3), focus_radius=5,
        )
        scene.vertices[:, 5:8] = 0.25
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        fake_motor = SimpleNamespace(
            mask=np.array([True, True, False]),
            caches={}, ao_suma=np.zeros(3), ao_n=0,
            rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((3, 3), 0.7),
        )
        original = scene.vertices[:, 5:8].copy()
        with patch("app.core.lightbake.Motor", return_value=fake_motor):
            result = android_bridge.lighting_enter()
        self.assertIn("Modo ILUMINACIÓN", result)
        self.assertTrue(np.all(scene.vertices[:2, 5:8] > original[:2]))
        self.assertTrue(np.all(scene.vertices[2, 5:8] == original[2]))
        self.assertIn("Vista previa", android_bridge.lighting_cancel())
        np.testing.assert_allclose(scene.vertices[:, 5:8], original)
        self.assertFalse(android_bridge._lighting_active)

    def test_lighting_ambient_validation_and_preset(self):
        android_bridge._lighting_active = True
        android_bridge._lighting_settings = {
            "ambiente": [46, 50, 58], "intensidad_ambiente": 1.0,
            "exposicion": 1.0, "suavizado": 0.5,
            "oclusion": True, "rebote": True, "sombra_lejana": False,
        }
        fake_motor = SimpleNamespace(
            mask=np.array([True, True]),
            caches={}, ao_suma=np.zeros(2), ao_n=3,
            rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((2, 3), 0.5),
        )
        android_bridge._lighting_motor = fake_motor
        self.renderer.scene = SimpleNamespace(
            vertices=np.zeros((2, 9), dtype=np.float32),
            focus_center=np.zeros(3), focus_radius=5,
            center=np.zeros(3), radius=10,
        )
        self.renderer.refresh_colors = lambda: None
        result = android_bridge.lighting_set_ambient(
            20, 30, 40, 125, 110, 35, False, True, True
        )
        self.assertIn("Ambiente actualizado", result)
        self.assertEqual(android_bridge._lighting_settings["ambiente"], [20, 30, 40])
        self.assertEqual(android_bridge._lighting_settings["intensidad_ambiente"], 1.25)
        self.assertFalse(android_bridge._lighting_settings["oclusion"])
        with self.assertRaisesRegex(ValueError, "intensidad"):
            android_bridge.lighting_set_ambient(20, 30, 40, 301)
        with patch("app.core.luces.ajustes_de_preset", return_value={
            "ambiente": [90, 80, 70], "intensidad_ambiente": 1.0,
            "exposicion": 1.0, "suavizado": 0.5,
            "oclusion": True, "rebote": False,
        }), patch("app.core.luces.luces_de_preset", return_value=[]):
            self.assertIn("Atardecer", android_bridge.lighting_apply_preset("atardecer"))

    def test_lighting_adds_and_removes_supported_light_types(self):
        scene = SimpleNamespace(
            vertices=np.zeros((2, 9), dtype=np.float32),
            focus_center=np.zeros(3), focus_radius=5,
            center=np.zeros(3), radius=10,
        )
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        android_bridge._lighting_active = True
        android_bridge._lighting_settings = {
            "ambiente": [46, 50, 58], "intensidad_ambiente": 1.0,
            "exposicion": 1.0, "suavizado": 0.0,
            "oclusion": False, "rebote": False,
        }
        android_bridge._lighting_lights = []
        android_bridge._lighting_motor = SimpleNamespace(
            mask=np.array([True, True]), caches={}, ao_suma=np.zeros(2),
            ao_n=0, rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((2, 3), 0.4),
        )
        result = android_bridge.lighting_add_light("punto")
        self.assertIn("1 luces", result)
        self.assertEqual(android_bridge.lighting_light_count(), 1)
        self.assertIn("punto", android_bridge.lighting_light_label(0))
        self.assertIn("eliminada", android_bridge.lighting_remove_light(0))
        self.assertEqual(android_bridge.lighting_light_count(), 0)
        with self.assertRaisesRegex(ValueError, "Tipo de luz"):
            android_bridge.lighting_add_light("laser")

    def test_lighting_configures_light_position_color_and_original_parameters(self):
        scene = SimpleNamespace(vertices=np.zeros((2, 9), dtype=np.float32))
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        android_bridge._lighting_active = True
        android_bridge._lighting_lights = [{
            "nombre": "Luz punto 1", "tipo": "punto",
            "pos": [1.0, 2.0, 3.0], "mira": [1.0, 2.0, 2.0],
            "color": [255, 244, 224], "energia": 1.0,
            "alcance": 400.0, "radio": 8.0, "angulo": 45.0,
            "ancho": 120.0, "alto": 120.0, "sombra": True,
        }]
        android_bridge._lighting_settings = {}
        android_bridge._lighting_motor = SimpleNamespace(
            mask=np.array([True, True]), caches={}, ao_suma=np.zeros(2),
            ao_n=0, rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((2, 3), 0.4),
        )
        self.assertEqual(len(android_bridge.lighting_light_values(0).split(",")), 13)
        result = android_bridge.lighting_configure_light(
            0, 10, 20, 30, 12, 34, 56, 125, 500, 12, 60, 200, 300, False
        )
        self.assertIn("actualizada", result)
        light = android_bridge._lighting_lights[0]
        self.assertEqual(light["pos"], [10.0, 20.0, 30.0])
        self.assertEqual(light["color"], [12, 34, 56])
        self.assertEqual(light["energia"], 1.25)
        self.assertEqual(light["alcance"], 500.0)
        self.assertFalse(light["sombra"])

    def test_lighting_gizmo_moves_selected_light_and_preserves_target_offset(self):
        scene = SimpleNamespace(vertices=np.zeros((2, 9), dtype=np.float32), draws=[])
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        self.renderer.lighting_gizmo_drag_values = lambda axis, start, end: (2.0, 0.0, 0.0)
        self.renderer.set_lighting_gizmo = lambda point: setattr(
            self.renderer, "lighting_gizmo_center", list(point) if point is not None else None
        )
        android_bridge._lighting_active = True
        android_bridge._lighting_selected_light = 0
        android_bridge._lighting_lights = [{
            "nombre": "Foco 1", "tipo": "foco",
            "pos": [1.0, 2.0, 3.0], "mira": [1.0, 2.0, 1.0],
            "color": [255, 255, 255], "energia": 1.0,
            "sombra": True,
        }]
        android_bridge._lighting_motor = SimpleNamespace(
            mask=np.array([True, True]), caches={}, ao_suma=np.zeros(2),
            ao_n=0, rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((2, 3), 0.5),
        )
        android_bridge._lighting_settings = {"oclusion": False}
        result = android_bridge.lighting_move_selected_light(
            0, 100, 100, 160, 100
        )
        self.assertIn("movida", result)
        self.assertEqual(android_bridge._lighting_lights[0]["pos"], [3.0, 2.0, 3.0])
        self.assertEqual(android_bridge._lighting_lights[0]["mira"], [3.0, 2.0, 1.0])
        self.assertEqual(self.renderer.lighting_gizmo_center, [3.0, 2.0, 3.0])

    def test_lighting_sky_toggle_and_excluded_parts_rebuild_bake_mask(self):
        parts = [
            SimpleNamespace(group=0, index=0, tex_index=0),
            SimpleNamespace(group=1, index=0, tex_index=0),
            SimpleNamespace(group=2, index=1, tex_index=0),
        ]
        android_bridge._model = SimpleNamespace(parts=parts)
        draws = [
            SimpleNamespace(part=parts[0], vert_start=0, vert_count=2),
            SimpleNamespace(part=parts[1], vert_start=2, vert_count=2),
            SimpleNamespace(part=parts[2], vert_start=4, vert_count=2),
        ]
        scene = SimpleNamespace(
            vertices=np.zeros((6, 9), dtype=np.float32), draws=draws,
            part_names={(0, 0): "Cielo", (1, 0): "Montaña", (2, 1): "Suelo"},
        )
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        android_bridge._lighting_active = True
        android_bridge._lighting_settings = {"ambiente": [46, 50, 58], "intensidad_ambiente": 1.0,
            "exposicion": 1.0, "suavizado": 0.0, "oclusion": False, "rebote": False}
        android_bridge._lighting_motor = SimpleNamespace(
            mask=np.ones(6, dtype=bool), caches={}, ao_suma=np.zeros(6),
            ao_n=0, rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((6, 3), 0.5),
        )
        android_bridge._lighting_base_mask = np.array(
            [False, False, True, True, True, True], dtype=bool
        )
        android_bridge._lighting_include_sky = False
        android_bridge._lighting_excluded_parts = set()
        android_bridge._lighting_refresh_mask()
        self.assertFalse(android_bridge._lighting_motor.mask[:2].any())
        self.assertTrue(android_bridge._lighting_motor.mask[2:].all())
        self.assertFalse(android_bridge._lighting_bake_mask()[:2].any())
        android_bridge.lighting_set_include_sky(True)
        self.assertFalse(android_bridge._lighting_motor.mask[:2].any())
        self.assertTrue(android_bridge._lighting_bake_mask()[:2].all())
        self.assertIn("1 partes", android_bridge.lighting_set_excluded_parts([1]))
        self.assertTrue(android_bridge._lighting_motor.mask[2:4].all())
        bake_mask = android_bridge._lighting_bake_mask()
        self.assertFalse(bake_mask[2:4].any())
        self.assertTrue(bake_mask[4:].all())
        self.assertEqual(android_bridge.lighting_part_label(1), "Montaña")
        self.assertTrue(android_bridge.lighting_part_excluded(1))

    def test_lighting_preview_advances_one_shadow_sample_per_frame(self):
        scene = SimpleNamespace(vertices=np.zeros((2, 9), dtype=np.float32), draws=[])
        self.renderer.scene = scene
        self.renderer.refresh_colors = lambda: None
        light = {"nombre": "Sol", "tipo": "sol", "pos": [0, 0, 2],
                 "mira": [0, 0, 0], "color": [255, 255, 255],
                 "energia": 1.0, "activa": True, "sombra": True}
        motor = SimpleNamespace(
            mask=np.array([True, True]), caches={}, ao_suma=np.zeros(2),
            ao_n=0, rebote_arr=None, _reb_clave=None,
            compuesto=lambda lights, settings: np.full((2, 3), 0.5),
            clave=lambda item: "sun",
        )
        def sample(item, stop, settings):
            current = motor.caches.get("sun", (None, 0))[1]
            motor.caches["sun"] = (None, current + 1)
            return True
        motor.muestra_sombra = sample
        android_bridge._lighting_active = True
        android_bridge._lighting_settings = {"oclusion": False}
        android_bridge._lighting_motor = motor
        android_bridge._lighting_lights = [light]
        with patch("app.core.lightbake.SOMBRA_MUESTRAS", 2):
            self.assertIn("1/2", android_bridge.lighting_preview_step())
            self.assertIn("2/2", android_bridge.lighting_preview_step())
            self.assertIn("completa", android_bridge.lighting_preview_step())

    def test_lighting_bake_writes_vertex_colors_through_format_codec(self):
        part = SimpleNamespace(group=1, index=0)
        scene = SimpleNamespace(vertices=np.zeros((2, 9), dtype=np.float32))
        self.renderer.scene = scene
        android_bridge._model = SimpleNamespace(parts=[part], data=b"original")
        android_bridge._format = "TTT"
        android_bridge._lighting_active = True
        android_bridge._lighting_settings = {}
        android_bridge._lighting_backup = np.zeros((2, 3), dtype=np.float32)

        class FakeMotor:
            mask = np.array([True, True])
            def trabajar(self, lights, settings, emit, stop, shadows, ao):
                emit(np.full((2, 3), 0.5), "Iluminación completa")

        android_bridge._lighting_motor = FakeMotor()
        android_bridge._lighting_lights = []
        with ExitStack() as stack:
            stack.enter_context(patch(
                "app.core.lightbake.hornear",
                return_value=np.array([[128, 128, 128], [128, 128, 128]], dtype=np.uint8),
            ))
            writer = stack.enter_context(patch(
                "app.core.vpaint.escribir", return_value=[(4, 0x1234)],
            ))
            codec = stack.enter_context(patch(
                "app.core.bma7.set_vertex_colors", return_value=b"baked-map",
            ))
            commit = stack.enter_context(patch.object(
                android_bridge, "_commit_geometry_edit",
            ))
            result = android_bridge.lighting_bake()
        self.assertIn("2 vértices", result)
        writer.assert_called_once()
        codec.assert_called_once_with(b"original", [(4, 0x1234)])
        commit.assert_called_once_with(b"baked-map")
        self.assertFalse(android_bridge._lighting_active)


    def test_collision_vertex_edit_moves_shared_vertex_instances(self):
        from app.core import brushes
        brush = brushes.Brush(
            brushes.MESH, "Malla", [0, 0, 0], [1, 1, 1],
            tris=np.array([
                [[0, 0, 0], [1, 0, 0], [0, 1, 0]],
                [[0, 0, 0], [0, 1, 0], [0, 0, 1]],
            ], dtype=np.float32),
        )
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_edit_mode = True
        self.assertEqual(android_bridge.collision_vertex_count(), 4)
        label = android_bridge.collision_vertex_label(0)
        self.assertIn("Vértice", label)
        result = android_bridge.transform_collision_vertex(0, 0.5, 0, 0)
        self.assertIn("desplazado", result)
        moved = np.asarray(brush.tris).reshape(-1, 3)
        self.assertEqual(int(np.isclose(moved[:, 0], 0.5).sum()), 2)

    def test_collision_mesh_reduction_uses_original_mesh_reducer(self):
        from app.core import brushes, malla
        tris = np.arange(18 * 3, dtype=np.float32).reshape(18, 3, 1)
        tris = np.concatenate([tris, np.zeros((18, 3, 2), dtype=np.float32)], axis=2)
        brush = brushes.Brush(brushes.MESH, "OBJ", [0, 0, 0], [1, 1, 1],
                              tris=tris)
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_edit_mode = True
        with patch.object(malla, "reducir", side_effect=lambda source, goal: source[:max(4, goal)]):
            result = android_bridge.reduce_collision_mesh(50)
        self.assertIn("18 → 9", result)
        self.assertEqual(len(brush.tris), 9)

    def test_collision_obj_import_uses_original_obj_reader(self):
        import os
        import tempfile
        android_bridge._collision_edit_mode = True
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "triangle.obj")
            with open(path, "w", encoding="utf-8") as stream:
                stream.write("o Triangle\nv 0 0 0\nv 1 0 0\nv 0 1 0\nf 1 2 3\n")
            result = android_bridge.import_collision_obj(path)
        self.assertIn("1 triángulos", result)
        self.assertEqual(len(android_bridge._collision_brushes), 1)
        self.assertEqual(android_bridge._collision_brushes[0].kind, "malla")

    def test_collision_capture_converts_selected_visual_geometry(self):
        from app.core import collision
        android_bridge._collision_edit_mode = True
        source = [((0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0))]
        verts = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
        faces = [(0, 1, 2)]
        planes = [(0, 1, 0, 0)]
        with ExitStack() as stack:
            stack.enter_context(patch.object(android_bridge, "_collision_source_triangles", return_value=(source, 0)))
            stack.enter_context(patch.object(collision, "weld", return_value=(verts, faces)))
            stack.enter_context(patch.object(collision, "filter_faces", return_value=(faces, planes)))
            stack.enter_context(patch.object(collision, "simplify", return_value=(faces, planes)))
            stack.enter_context(patch("app.viewer3d.scene.conv", side_effect=lambda x, y, z: (x, y, z)))
            result = android_bridge.capture_selected_collision(60, 15)
        self.assertIn("1 caras", result)
        self.assertEqual(len(android_bridge._collision_brushes), 1)

    def test_collision_clip_uses_cylinder_pipeline_and_replaces_clip_helper(self):
        from app.core import brushes, collision
        android_bridge._collision_edit_mode = True
        source = [((0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0))]
        verts = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
        faces = [(0, 1, 2)]
        planes = [(0, 1, 0, 0)]
        with patch.object(android_bridge, "_collision_source_triangles", return_value=(source, 0)):
            clip_status = android_bridge.start_collision_clip()
            self.assertIn("preparado", clip_status)
            with ExitStack() as stack:
                stack.enter_context(patch.object(collision, "weld", side_effect=[(verts, faces), (verts, faces)]))
                stack.enter_context(patch.object(collision, "filter_faces", side_effect=[(faces, planes), (faces, planes)]))
                stack.enter_context(patch.object(collision, "simplify", return_value=(faces, planes)))
                stack.enter_context(patch.object(collision, "clip_to_cylinder", return_value=source))
                stack.enter_context(patch.object(collision, "drape", return_value=source))
                stack.enter_context(patch("app.viewer3d.scene.conv", side_effect=lambda x, y, z: (x, y, z)))
                result = android_bridge.finish_collision_clip(60, 15)
        self.assertIn("Recorte generado", result)
        self.assertEqual(android_bridge._collision_brushes[-1].kind, brushes.MESH)

    def test_collision_bake_settings_validate_and_persist_all_original_controls(self):
        defaults = android_bridge.collision_bake_settings()
        self.assertEqual(defaults["slope"], 60.0)
        result = android_bridge.configure_collision_bake(75, 10, 800, False, False, False, 12, True, True)
        self.assertIn("guardados", result)
        settings = android_bridge.collision_bake_settings()
        self.assertEqual(settings["max_faces"], 800)
        self.assertFalse(settings["walls"])
        self.assertFalse(settings["process_original"])
        self.assertFalse(settings["skip_alpha"])
        self.assertEqual(settings["height"], 12.0)
        self.assertTrue(settings["flatten"])
        self.assertTrue(settings["compensate"])
        with self.assertRaises(ValueError): android_bridge.configure_collision_bake(100, 10, 0)
        android_bridge.configure_collision_bake()

    def test_collision_multi_vertex_transform_and_delete(self):
        from app.core import brushes
        tris = np.array([
            [[0, 0, 0], [1, 0, 0], [0, 1, 0]],
            [[5, 0, 0], [6, 0, 0], [5, 1, 0]],
        ], dtype=np.float32)
        brush = brushes.Brush(brushes.MESH, "Malla", [0, 0, 0], [1, 1, 1], tris=tris)
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_edit_mode = True
        self.assertIn("2 vértices desplazados", android_bridge.transform_collision_vertices([0, 3], 0.5, 0, 0))
        self.assertTrue(np.allclose(brush.tris[0, 0], [0.5, 0, 0]))
        self.assertTrue(np.allclose(brush.tris[1, 0], [5.5, 0, 0]))
        result = android_bridge.delete_collision_vertices([0])
        self.assertIn("1 triángulos eliminados", result)
        self.assertEqual(len(brush.tris), 1)
    def test_destructible_collision_target_loads_standing_or_broken_submesh(self):
        face = SimpleNamespace(idx=(0, 1, 2), flag=2)
        mesh = SimpleNamespace(vertices=[(0., 0., 0.), (1., 0., 0.), (0., 0., 1.)], faces=[face])
        sub = SimpleNamespace(ex_ref=0, flag=1, mesh=mesh)
        zone = SimpleNamespace(submeshes=[sub])
        android_bridge._model = SimpleNamespace(ex=[object()], sp2=[zone])
        with patch.object(android_bridge, "_collision_refresh_overlay"):
            result = android_bridge.select_collision_destructible_target(0, 1)
        self.assertIn("estado roto", result)
        self.assertEqual(android_bridge.collision_destructible_count(), 1)
        self.assertEqual(android_bridge._collision_target_ex, 0)
        self.assertEqual(android_bridge._collision_target_flag, 1)
        self.assertEqual(len(android_bridge._collision_brushes), 1)
        self.assertEqual(android_bridge._collision_brushes[0].surface, 2)
        self.assertFalse(android_bridge._collision_brushes[0].user)
    def test_collision_cancel_restores_backup_and_visibility_rename_work(self):
        from app.core import brushes
        brush = brushes.Brush(brushes.MESH, "Malla", [1, 2, 3], [1, 1, 1],
                              tris=np.array([[[0, 0, 0], [1, 0, 0], [0, 1, 0]]], dtype=np.float32))
        brush.user = True
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        self.assertIn("activo", android_bridge.toggle_collision_edit())
        android_bridge.transform_collision_brush("move", 10, 0, 0)
        self.assertIn("oculta", android_bridge.collision_set_brush_visibility(0, False))
        self.assertIn("renombrada", android_bridge.collision_rename_brush(0, "Suelo ajustado"))
        self.assertIn("descartados", android_bridge.cancel_collision_edit())
        self.assertEqual(android_bridge._collision_brushes[0].pos, [1, 2, 3])
        self.assertEqual(android_bridge._collision_brushes[0].name, "Malla")
        self.assertTrue(android_bridge._collision_brushes[0].visible)
        self.assertFalse(android_bridge._collision_edit_mode)
    def test_collision_multi_selection_group_transform_duplicate_and_surface(self):
        from app.core import brushes
        def make(name, x):
            b = brushes.Brush(brushes.MESH, name, [x, 0, 0], [1, 1, 1],
                tris=np.array([[[0, 0, 0], [1, 0, 0], [0, 1, 0]]], dtype=np.float32))
            b.user = True
            return b
        android_bridge._collision_brushes = [make("A", 0), make("B", 5)]
        android_bridge._collision_edit_mode = True
        self.assertIn("2 piezas", android_bridge.select_collision_brushes([0, 1]))
        self.assertIn("2 piezas", android_bridge.transform_collision_brushes("move", 2, 0, 0))
        self.assertEqual(android_bridge._collision_brushes[0].pos, [2, 0, 0])
        self.assertEqual(android_bridge._collision_brushes[1].pos, [7, 0, 0])
        self.assertIn("aplicada a 2 piezas", android_bridge.set_collision_surface(16))
        self.assertEqual([b.surface for b in android_bridge._collision_brushes], [16, 16])
        self.assertIn("2 piezas duplicadas", android_bridge.duplicate_collision_brushes())
        self.assertEqual(android_bridge.collision_brush_count(), 4)
        self.assertIn("2 piezas eliminadas", android_bridge.delete_collision_brushes())
        self.assertEqual(android_bridge.collision_brush_count(), 2)
    def test_destructible_collision_bake_writes_selected_ex_state(self):
        from app.core import brushes, collision
        brush = brushes.Brush(brushes.MESH, "Pieza nueva", [0, 0, 0], [1, 1, 1],
            tris=np.array([[[0, 0, 0], [1, 0, 0], [0, 1, 0]]], dtype=np.float32))
        brush.user = True
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_edit_mode = True
        android_bridge._collision_target_ex = 2
        android_bridge._collision_target_flag = 1
        android_bridge._model = SimpleNamespace(data=b"original", ex=[object(), object(), object()], sp2=[])
        android_bridge._container = SimpleNamespace(entries=[], set_entry=lambda i, data: android_bridge._container.entries.append((i, data)))
        android_bridge._entry_index = 4
        self.renderer.camera.target = np.array([0., 0., 0.], dtype=np.float32)
        intermediate = SimpleNamespace(sp2=[SimpleNamespace(index=0)])
        parsed = SimpleNamespace(parts=[], textures=[], ex=[object(), object(), object()], sp2=[])
        built = SimpleNamespace(draws=[object()])
        verts = [(0., 0., 0.), (1., 0., 0.), (0., 0., 1.)]
        faces = [(0, 1, 2)]
        planes = [(0., 1., 0., 0.)]
        with ExitStack() as stack:
            stack.enter_context(patch.object(collision, "tolerancia", return_value=0.5))
            stack.enter_context(patch.object(collision, "weld", return_value=(verts, faces)))
            stack.enter_context(patch.object(collision, "filter_faces", return_value=(faces, planes)))
            stack.enter_context(patch.object(collision, "simplify", return_value=(faces, planes)))
            stack.enter_context(patch.object(collision, "remove_submeshes", return_value=(b"clean", 0)))
            stack.enter_context(patch.object(collision, "zones_for_box", return_value=[0]))
            writer = stack.enter_context(patch.object(collision, "write_submesh", return_value=b"written"))
            stack.enter_context(patch.object(android_bridge, "_parse_map", side_effect=[intermediate, parsed]))
            stack.enter_context(patch("app.viewer3d.scene.build", return_value=built))
            stack.enter_context(patch.object(android_bridge, "_collision_refresh_overlay"))
            stack.enter_context(patch.object(android_bridge, "select_collision_destructible_target", return_value="reloaded"))
            result = android_bridge._apply_destructible_collision_brushes(android_bridge.collision_bake_settings())
        writer.assert_called_once()
        self.assertEqual(android_bridge._container.entries, [(4, b"written")])
        self.assertIn("Colisión destructible aplicada", result)
    def test_collision_vertex_rotate_and_scale_modes(self):
        from app.core import brushes
        tris = np.array([[[0, 0, 0], [2, 0, 0], [0, 2, 0]]], dtype=np.float32)
        brush = brushes.Brush(brushes.MESH, "Malla", [0, 0, 0], [1, 1, 1], tris=tris)
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_edit_mode = True
        android_bridge.transform_collision_vertices([0, 2], 2, 1, 1, False, "scale")
        self.assertTrue(np.allclose(brush.tris[0, 0], [-1, 0, 0]))
        self.assertTrue(np.allclose(brush.tris[0, 1], [3, 0, 0]))
        android_bridge.transform_collision_vertices([0, 2], 0, 0, 90, False, "rotate")
        self.assertTrue(np.allclose(brush.tris[0, 0], [1, -2, 0], atol=1e-5))
        self.assertTrue(np.allclose(brush.tris[0, 1], [1, 2, 0], atol=1e-5))
    def test_baking_modified_original_surface_replaces_stale_sp2_mesh(self):
        from app.core import brushes, collision
        tris = np.array([[[10, 0, 0], [11, 0, 0], [10, 1, 0]]], dtype=np.float32)
        brush = brushes.Brush(brushes.MESH, "SP2 editado", [0, 0, 0], [1, 1, 1], tris=tris, surface=2)
        brush.user = False
        brush.dirty = True
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_selected_indices = {0}
        android_bridge._collision_edit_mode = True
        android_bridge._model = SimpleNamespace(data=b"original-map", sp2=[object()], parts=[], textures=[])
        android_bridge._container = SimpleNamespace(set_entry=lambda index, data: None)
        android_bridge._entry_index = 1
        self.renderer.camera.target = np.array([0., 0., 0.], dtype=np.float32)
        parsed = SimpleNamespace(parts=[], textures=[], sp2=[])
        built = SimpleNamespace(draws=[object()])
        cells = [{"faces": [0]}]
        verts = [(10., 0., 0.), (11., 0., 0.), (10., 0., 1.)]
        faces = [(0, 1, 2)]
        planes = [(0., 1., 0., 0.)]
        old_triangles = [((0., 0., 0.), (1., 0., 0.), (0., 0., 1.))]
        with ExitStack() as stack:
            stack.enter_context(patch.object(collision, "existing_by_flag", return_value={2: old_triangles}))
            stack.enter_context(patch.object(collision, "tolerancia", return_value=0.5))
            weld = stack.enter_context(patch.object(collision, "weld", return_value=(verts, faces)))
            stack.enter_context(patch.object(collision, "filter_faces", return_value=(faces, planes)))
            stack.enter_context(patch.object(collision, "simplify", return_value=(faces, planes)))
            stack.enter_context(patch.object(collision, "grid_from_map", return_value=cells))
            stack.enter_context(patch.object(collision, "assign", return_value=(cells, 0)))
            stack.enter_context(patch.object(collision, "write", return_value=b"edited-map"))
            stack.enter_context(patch.object(android_bridge, "_parse_map", return_value=parsed))
            stack.enter_context(patch("app.viewer3d.scene.build", return_value=built))
            stack.enter_context(patch.object(android_bridge, "_load_collision_brushes"))
            stack.enter_context(patch.object(android_bridge, "_collision_refresh_overlay"))
            result = android_bridge.apply_collision_brushes()
        self.assertEqual(len(weld.call_args.args[0]), 1)
        self.assertTrue(np.allclose(weld.call_args.args[0][0][0], (10., 0., 0.)))
        self.assertIn("Colisión aplicada", result)
    def test_deleting_original_collision_marks_surface_for_removal(self):
        from app.core import brushes
        brush = brushes.Brush(brushes.MESH, "Original", [0, 0, 0], [1, 1, 1],
            tris=np.array([[[0, 0, 0], [1, 0, 0], [0, 1, 0]]], dtype=np.float32),
            surface=16)
        brush.user = False
        android_bridge._collision_brushes = [brush]
        android_bridge._collision_selected = 0
        android_bridge._collision_selected_indices = {0}
        android_bridge._collision_edit_mode = True
        android_bridge._collision_removed_surfaces = set()
        result = android_bridge.delete_collision_brushes()
        self.assertIn("1 piezas eliminadas", result)
        self.assertEqual(android_bridge._collision_removed_surfaces, {16})
        self.assertEqual(android_bridge.collision_brush_count(), 0)

    def test_undo_collision_edit_restores_deleted_brush_and_surface_state(self):
        from app.core import brushes
        original = brushes.Brush(brushes.BOX, "Original", [1, 2, 3], [4, 5, 6])
        android_bridge._collision_brushes = [original]
        android_bridge._collision_selected = 0
        android_bridge._collision_selected_indices = {0}
        android_bridge._collision_edit_mode = True
        android_bridge._collision_removed_surfaces = set()
        with patch.object(android_bridge, "_collision_refresh_overlay"):
            android_bridge._collision_snapshot("eliminar")
            android_bridge._collision_brushes.clear()
            android_bridge._collision_removed_surfaces.add(16)
            result = android_bridge.undo_collision_edit()
        self.assertIn("deshecho", result)
        self.assertEqual(len(android_bridge._collision_brushes), 1)
        self.assertEqual(android_bridge._collision_brushes[0].name, "Original")
        self.assertEqual(android_bridge._collision_brushes[0].pos, [1, 2, 3])
        self.assertEqual(android_bridge._collision_removed_surfaces, set())
        self.assertEqual(android_bridge._collision_selected_indices, {0})

    def test_collision_undo_keeps_separate_geometry_import_and_generation_steps(self):
        from app.core import brushes
        original = brushes.Brush(brushes.BOX, "Base", [0, 0, 0], [1, 1, 1])
        android_bridge._collision_brushes = [original]
        android_bridge._collision_selected = 0
        android_bridge._collision_selected_indices = {0}
        android_bridge._collision_edit_mode = True
        android_bridge._collision_removed_surfaces = set()
        android_bridge._collision_undo_stack.clear()
        with patch.object(android_bridge, "_collision_refresh_overlay"):
            android_bridge._collision_snapshot("importar-obj", coalesce=False)
            imported = brushes.Brush(brushes.MESH, "Importada", [2, 0, 0], [1, 1, 1])
            android_bridge._collision_brushes.append(imported)
            android_bridge._collision_snapshot("capturar-geometria", coalesce=False)
            captured = brushes.Brush(brushes.MESH, "Capturada", [4, 0, 0], [1, 1, 1])
            android_bridge._collision_brushes.append(captured)
            android_bridge.undo_collision_edit()
            self.assertEqual([item.name for item in android_bridge._collision_brushes], ["Base", "Importada"])
            android_bridge.undo_collision_edit()
            self.assertEqual([item.name for item in android_bridge._collision_brushes], ["Base"])

    def test_collision_undo_map_snapshot_restores_previous_map_entry(self):
        from app.core import brushes
        old_model = SimpleNamespace(data=b"old-map")
        parsed_model = SimpleNamespace(data=b"old-map", parts=[])
        built = SimpleNamespace(draws=[object()])
        container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._model = old_model
        android_bridge._container = container
        android_bridge._entry_index = 3
        android_bridge._format = "TTT"
        android_bridge._collision_edit_mode = True
        android_bridge._collision_brushes = [brushes.Brush(brushes.BOX, "Before", [0, 0, 0], [1, 1, 1])]
        android_bridge._collision_selected = 0
        android_bridge._collision_selected_indices = {0}
        android_bridge._collision_removed_surfaces = set()
        android_bridge._collision_undo_stack.clear()
        with patch("app.android_bridge._parse_map", return_value=parsed_model), \
             patch("app.viewer3d.scene.build", return_value=built), \
             patch.object(android_bridge, "_collision_refresh_overlay"):
            android_bridge._collision_snapshot("generar-colision", coalesce=False, include_map=True)
            android_bridge._model = SimpleNamespace(data=b"new-map")
            android_bridge._collision_brushes.clear()
            android_bridge._collision_edit_mode = False
            result = android_bridge.undo_collision_edit()
        self.assertIn("deshecho", result)
        container.set_entry.assert_called_once_with(3, b"old-map")
        self.assertEqual(android_bridge._model.data, b"old-map")
        self.assertTrue(android_bridge._collision_edit_mode)
        self.assertEqual([item.name for item in android_bridge._collision_brushes], ["Before"])

    def test_undo_collision_edit_requires_edit_mode_and_history(self):
        android_bridge._collision_edit_mode = False
        with self.assertRaisesRegex(RuntimeError, "modo edición"):
            android_bridge.undo_collision_edit()
        android_bridge._collision_edit_mode = True
        android_bridge._collision_undo_stack.clear()
        with self.assertRaisesRegex(RuntimeError, "No hay cambios"):
            android_bridge.undo_collision_edit()

    def test_switching_destructible_target_clears_previous_removed_surfaces(self):
        android_bridge._model = SimpleNamespace(ex=[object(), object()], sp2=[])
        android_bridge._collision_edit_mode = False
        android_bridge._collision_removed_surfaces = {16, 32}
        with patch.object(android_bridge, "_collision_refresh_overlay"):
            android_bridge.select_collision_destructible_target(1, 0)
        self.assertEqual(android_bridge._collision_removed_surfaces, set())
        self.assertEqual(android_bridge._collision_target_ex, 1)
        self.assertEqual(android_bridge._collision_target_flag, 0)

    def test_vertex_editor_uses_original_editorvertices_for_selected_parts(self):
        part0 = SimpleNamespace(group=1, index=0)
        part1 = SimpleNamespace(group=2, index=1)
        android_bridge._model = SimpleNamespace(parts=[part0, part1])
        android_bridge._selected_parts = {1}
        scene = SimpleNamespace(radius=10.0, vertices=np.zeros((1, 3), dtype=np.float32))
        self.renderer.scene = scene
        self.renderer.width = 320
        self.renderer.height = 240
        self.renderer.camera.view_projection = lambda *args: np.eye(4, dtype=np.float32)
        self.renderer.set_vertex_edit_overlay = lambda *args: None
        self.renderer.refresh_vertices = lambda: None

        class FakeEditorVertices:
            def __init__(self, model, fmt, source_scene, keys):
                self.keys = keys
                self.puntos = np.asarray([[1.0, 2.0, 3.0]])
                self.filas = [np.asarray([0], dtype=np.int64)]
                self.sel = set()
            def capas(self):
                selected = self.puntos[sorted(self.sel)] if self.sel else None
                return self.puntos.copy(), selected, np.empty((0, 3), dtype=np.float32)
            def pick(self, *args):
                self.sel = {0}
            def seleccionar_todo(self, deselect=False):
                self.sel = set() if deselect else {0}
            def pivote(self):
                return (1.0, 2.0, 3.0)
            def empezar(self):
                self.started = True
            def candidatos_iman(self):
                return np.asarray([[5.0, 5.0, 5.0]])
            def transformar(self, matrix, snap=None):
                self.last_transform = (matrix, snap)

        with patch("app.ui.vertices.EditorVertices", FakeEditorVertices):
            status = android_bridge.vertex_editor_enable(True)
            self.assertIn("1 vértices únicos", status)
            self.assertEqual(android_bridge._vertex_editor.keys, [(2, 1)])
            picked = android_bridge.vertex_editor_pick(20, 30)
            self.assertIn("1 vértices seleccionados", picked)
            self.assertEqual(scene.vertices[0].tolist(), [1.0, 2.0, 3.0])
            selected = android_bridge.vertex_editor_select_all(True)
            self.assertIn("0 vértices seleccionados", selected)
            android_bridge._vertex_editor.sel = {0}
            android_bridge.vertex_editor_set_snap(True)
            transformed = android_bridge.vertex_editor_transform("move", 2.0, 0.0, -1.0)
            self.assertIn("previsualizados", transformed)
            matrix, snap = android_bridge._vertex_editor.last_transform
            self.assertEqual(matrix[:3, 3].tolist(), [2.0, 0.0, -1.0])
            self.assertIsNotNone(snap)

    def test_vertex_editor_snap_setting_is_explicit(self):
        class FakeEditor:
            pass
        android_bridge._vertex_editor = FakeEditor()
        self.assertIn("activado", android_bridge.vertex_editor_set_snap(True))
        self.assertTrue(android_bridge._vertex_editor_snap)
        self.assertIn("desactivado", android_bridge.vertex_editor_set_snap(False))
        self.assertFalse(android_bridge._vertex_editor_snap)



    def test_reduce_selected_visual_geometry_uses_original_mesh_reducer(self):
        triangles = [
            ((0., 0., 0., 0., 0., 0), (1., 0., 0., 1., 0., 0), (0., 1., 0., 0., 1., 0)),
            ((0., 0., 0., 0., 0., 0), (0., 1., 0., 0., 1., 0), (0., 0., 1., 0., 0., 0)),
        ]
        android_bridge._selected_parts = {0, 1}
        with patch("app.core.malla.leer_parte", return_value=triangles), \
             patch("app.core.malla.reducir", return_value=triangles[:1]) as reducer, \
             patch.object(android_bridge, "_vertex_editor_build_map", return_value=(b"rebuilt", True)) as build, \
             patch.object(android_bridge, "_commit_geometry_edit") as commit:
            result = android_bridge.reduce_selected_geometry(50)
        self.assertIn("2 partes visuales reducidas", result)
        self.assertIn("4 → 2 triángulos", result)
        self.assertEqual(reducer.call_count, 2)
        changes = build.call_args.args[0]
        self.assertEqual(set(changes), {(1, 0), (2, 1)})
        commit.assert_called_once_with(b"rebuilt", already_compacted=True)

    def test_reduce_selected_visual_geometry_rejects_invalid_percentage(self):
        with self.assertRaises(ValueError):
            android_bridge.reduce_selected_geometry(0)

    def test_import_visual_obj_reuses_obj_reader_and_inserts_selected_texture(self):
        from app.core import obj, malla
        import tempfile
        parsed_obj = {
            "nombre": "Prueba",
            "piezas": [{
                "material": "MaterialA",
                "tris": [(
                    (0., 0., 0., 0., 0., None),
                    (1., 0., 0., 1., 0., None),
                    (0., 1., 0., 0., 1., None),
                )],
            }],
        }
        imported_model = SimpleNamespace(parts=[
            SimpleNamespace(group=1, index=5, gindex=5)
        ])
        android_bridge._selected_part = 0
        android_bridge._selected_parts = {0}
        with tempfile.NamedTemporaryFile(suffix=".obj") as source, \
             patch.object(obj, "leer", return_value=parsed_obj) as reader, \
             patch.object(malla, "insertar_varias", return_value=(b"rebuilt", [(1, 5)])) as insert, \
             patch("app.core.bma7.parse", return_value=imported_model), \
             patch("app.core.compactor.compact", return_value=b"compact"), \
             patch("app.core.compactor.verify", return_value=True), \
             patch.object(android_bridge, "_commit_geometry_edit") as commit:
            result = android_bridge.import_visual_obj(source.name, 2.0, "Y")
        reader.assert_called_once_with(source.name, 2.0, "Y")
        entries = insert.call_args.args[2]
        self.assertEqual(insert.call_args.args[3], 1)
        self.assertEqual(entries[0][1], 0)
        self.assertEqual(len(entries[0][0]), 1)
        self.assertIn("OBJ visual importado", result)
        commit.assert_called_once_with(
            b"compact", select_ids={("TTT", 1, 5)}, already_compacted=True
        )


    def test_create_texture_uses_ttt_native_builder_and_commits_entry(self):
        import tempfile
        from PIL import Image
        model = SimpleNamespace(data=b"map", parts=[], textures=[])
        parsed = SimpleNamespace(data=b"edited", parts=[], textures=[object()])
        container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._container = container
        android_bridge._entry_index = 4
        with tempfile.NamedTemporaryFile(suffix=".png") as source:
            Image.new("RGBA", (8, 8), (120, 80, 40, 255)).save(source.name)
            with patch("app.core.builder.new_texture", return_value=(b"edited", 0)) as writer, \
                 patch("app.core.bma7.parse", return_value=parsed), \
                 patch.object(android_bridge, "_build_scene"), \
                 patch.object(android_bridge, "_sync_selection_visuals"):
                result = android_bridge.create_texture(source.name, 8, 8, 16)
        writer.assert_called_once()
        container.set_entry.assert_called_once_with(4, b"edited")
        self.assertIn("Textura 1 creada", result)

    def test_select_parts_using_texture_selects_all_matching_parts(self):
        android_bridge._model = SimpleNamespace(
            textures=[object(), object()],
            parts=[
                SimpleNamespace(tex_index=0, group=1, index=0),
                SimpleNamespace(tex_index=1, group=1, index=1),
                SimpleNamespace(tex_index=0, group=2, index=0),
            ])
        android_bridge._selected_parts.clear()
        result = android_bridge.select_parts_using_texture(0)
        self.assertEqual(android_bridge._selected_parts, {0, 2})
        self.assertIn("2 partes", result)

    def test_select_parts_using_texture_clears_when_unused(self):
        android_bridge._model = SimpleNamespace(
            textures=[object(), object()],
            parts=[SimpleNamespace(tex_index=1, group=1, index=0)])
        android_bridge._selected_parts = {0}
        result = android_bridge.select_parts_using_texture(0)
        self.assertEqual(android_bridge._selected_parts, set())
        self.assertIn("Ninguna parte", result)

    def test_purge_unused_textures_uses_ttt_builder(self):
        model = SimpleNamespace(textures=[object(), object(), object()],
                                parts=[SimpleNamespace(tex_index=0)],
                                data=b"original")
        parsed = SimpleNamespace(textures=[object(), object()],
                                 parts=[SimpleNamespace(group=1,index=0)])
        container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._model = model
        android_bridge._format = "TTT"
        android_bridge._container = container
        android_bridge._entry_index = 4
        with patch("app.core.builder.purge_textures", return_value=(b"edited", [1])), \
             patch("app.core.bma7.parse", return_value=parsed), \
             patch.object(android_bridge, "_build_scene"), \
             patch.object(android_bridge, "_sync_selection_visuals"):
            result = android_bridge.purge_unused_textures()
        container.set_entry.assert_called_once_with(4, b"edited")
        self.assertIs(android_bridge._model, parsed)
        self.assertIn("1 texturas", result)

    def test_delete_texture_uses_ttt_native_remapper_and_keeps_references_valid(self):
        original = SimpleNamespace(data=b"map", parts=[], textures=[object(), object(), object()])
        parsed = SimpleNamespace(data=b"edited", parts=[], textures=[object(), object()])
        container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._model = original
        android_bridge._format = "TTT"
        android_bridge._container = container
        android_bridge._entry_index = 2
        with patch("app.core.builder.set_texture_set", return_value=b"edited") as writer, \
             patch("app.core.bma7.parse", return_value=parsed), \
             patch.object(android_bridge, "_build_scene"), \
             patch.object(android_bridge, "_sync_selection_visuals"):
            result = android_bridge.delete_texture_at(1, 2)
        writer.assert_called_once()
        self.assertEqual(writer.call_args.args[1], [0, 2])
        self.assertEqual(writer.call_args.args[2], {0: 0, 2: 1, 1: 1})
        container.set_entry.assert_called_once_with(2, b"edited")
        self.assertIn("quedan 2", result)

    def test_export_texture_at_rejects_invalid_index_without_decoding(self):
        android_bridge._model = SimpleNamespace(data=b"map", textures=[object()])
        android_bridge._format = "TTT"
        with self.assertRaisesRegex(ValueError, "fuera de rango"):
            android_bridge.export_texture_at(4, "unused.png")

    def test_create_texture_rejects_unsupported_palette_before_reading_image(self):
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(data=b"map", parts=[], textures=[])
        android_bridge._container = object()
        android_bridge._entry_index = 0
        with self.assertRaisesRegex(ValueError, "16 o 256"):
            android_bridge.create_texture("missing.png", 64, 64, 32)

    def test_delete_texture_rejects_deleting_last_remaining_texture(self):
        android_bridge._model = SimpleNamespace(textures=[object()])
        android_bridge._container = object()
        android_bridge._entry_index = 0
        with self.assertRaisesRegex(ValueError, "al menos una textura"):
            android_bridge.delete_texture_at(0, 0)

    def test_replace_texture_at_rejects_invalid_index_before_opening_file(self):
        android_bridge._model = SimpleNamespace(textures=[object()])
        android_bridge._container = object()
        android_bridge._entry_index = 0
        with self.assertRaisesRegex(ValueError, "fuera de rango"):
            android_bridge.replace_texture_at(3, "no-existe.png")

    def test_texture_library_uses_bt3_native_texture_codec(self):
        import json
        from PIL import Image
        texture = SimpleNamespace(width=8, height=8, n_colors=16, pix_size=32)
        android_bridge._model = SimpleNamespace(data=b"bt3", parts=[], textures=[texture])
        android_bridge._format = "BT3"
        preview = Image.new("RGBA", (8, 8), (255, 0, 0, 255))
        with patch("app.core.BT3.ctex_BT3.check", return_value=[]), \
             patch("app.core.BT3.ctex_BT3.decode", return_value=(preview, None)) as decoder:
            payload = json.loads(android_bridge.texture_library_payload())
        decoder.assert_called_once()
        self.assertEqual(payload["format"], "BT3")
        self.assertEqual(payload["textures"][0]["width"], 8)
        self.assertTrue(payload["textures"][0]["preview"])
        preview.close()


    def test_object_texture_library_reuses_epck_decoder_and_returns_thumbnails(self):
        import json
        from PIL import Image
        from app.core.BT3 import epck_BT3
        image = Image.new("RGBA", (16, 8), (20, 40, 60, 255))
        obj = [b"texture-bank", b"geometry", b"animation"]
        entry = SimpleNamespace(data=b"epck")
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"")] * 8 + [entry])
        android_bridge._format = "BT3"
        android_bridge._container = container
        texture = SimpleNamespace(n_colors=16, pix_size=128)
        with patch.object(epck_BT3, "objetos", return_value=[obj]), \
             patch.object(epck_BT3, "imagenes", return_value=[image]), \
             patch.object(epck_BT3, "texturas", return_value=[texture]):
            payload = json.loads(android_bridge.object_texture_library_payload())
        self.assertEqual(len(payload["objects"]), 1)
        self.assertEqual(payload["objects"][0]["textures"][0]["width"], 16)
        self.assertTrue(payload["objects"][0]["textures"][0]["preview"])

    def test_replace_object_texture_uses_original_epck_writer(self):
        import tempfile
        from PIL import Image
        from app.core.BT3 import epck_BT3
        obj = [b"texture-bank", b"geometry", b"animation"]
        entry = SimpleNamespace(data=b"epck")
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"")] * 8 + [entry],
                                    set_entry=unittest.mock.Mock())
        android_bridge._format = "BT3"
        android_bridge._container = container
        with tempfile.NamedTemporaryFile(suffix=".png") as source:
            Image.new("RGBA", (8, 8), (90, 80, 70, 255)).save(source.name)
            with patch.object(epck_BT3, "objetos", return_value=[obj]), \
                 patch.object(epck_BT3, "texturas", return_value=[object()]), \
                 patch.object(epck_BT3, "reemplazar", return_value=["updated", b"geo", b"anim"]) as replace, \
                 patch.object(epck_BT3, "construir", return_value=b"rebuilt") as build:
                result = android_bridge.replace_object_texture_at(0, 0, source.name)
        replace.assert_called_once()
        build.assert_called_once_with([["updated", b"geo", b"anim"]])
        container.set_entry.assert_called_once_with(epck_BT3.ENTRADA, b"rebuilt")
        self.assertIn("reemplazada", result)

    def test_export_object_texture_uses_original_epck_decoder(self):
        import tempfile
        from PIL import Image
        from app.core.BT3 import epck_BT3
        obj = [b"texture-bank", b"geometry", b"animation"]
        image = Image.new("RGBA", (8, 8), (1, 2, 3, 255))
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"")] * 8 +
                                    [SimpleNamespace(data=b"epck")])
        android_bridge._format = "BT3"
        android_bridge._container = container
        with tempfile.NamedTemporaryFile(suffix=".png") as output, \
             patch.object(epck_BT3, "objetos", return_value=[obj]), \
             patch.object(epck_BT3, "imagenes", return_value=[image]):
            result = android_bridge.export_object_texture_at(0, 0, output.name)
            with open(output.name, "rb") as saved:
                self.assertTrue(saved.read().startswith(bytes((137, 80, 78, 71))))
        self.assertIn("exportada", result)


    def test_replace_bt3_special_texture_uses_ctex_writer(self):
        import tempfile
        from PIL import Image
        from app.core.BT3 import ctex_BT3
        texture = SimpleNamespace(width=8, height=8, n_colors=16, pix_size=32)
        entries = [SimpleNamespace(data=b"entry") for _ in range(21)]
        container = SimpleNamespace(entries=entries, set_entry=unittest.mock.Mock())
        android_bridge._format = "BT3"
        android_bridge._container = container
        with tempfile.NamedTemporaryFile(suffix=".png") as source:
            Image.new("RGBA", (8, 8), (40, 50, 60, 255)).save(source.name)
            with patch.object(ctex_BT3, "parse", return_value=[texture]), \
                 patch.object(ctex_BT3, "replace", return_value=b"special-edited") as writer:
                result = android_bridge.replace_special_texture_at(10, 0, source.name)
        writer.assert_called_once_with(b"entry", texture, unittest.mock.ANY)
        container.set_entry.assert_called_once_with(10, b"special-edited")
        self.assertIn("reemplazada", result)

    def test_replace_ttt_special_texture_uses_atex_builder_and_barrier_mark(self):
        import tempfile
        from PIL import Image
        from app.core import atex
        texture = SimpleNamespace(width=8, height=8, n_colors=16, pix_size=32)
        entries = [SimpleNamespace(data=b"entry") for _ in range(21)]
        container = SimpleNamespace(entries=entries, set_entry=unittest.mock.Mock())
        android_bridge._format = "TTT"
        android_bridge._container = container
        with tempfile.NamedTemporaryFile(suffix=".png") as source:
            Image.new("RGBA", (8, 8), (40, 50, 60, 255)).save(source.name)
            with patch.object(atex, "parse", return_value=[texture]), \
                 patch.object(atex, "build", return_value=b"atex-edited") as writer:
                result = android_bridge.replace_special_texture_at(20, 0, source.name)
        writer.assert_called_once_with(8, 8, 16, unittest.mock.ANY, 1)
        container.set_entry.assert_called_once_with(20, b"atex-edited")
        self.assertIn("Barrera", result)

    def test_delete_special_texture_entry_uses_container_entry_removal(self):
        entries = [SimpleNamespace(data=b"entry") for _ in range(21)]
        container = SimpleNamespace(entries=entries, set_entry=unittest.mock.Mock())
        android_bridge._format = "BT3"
        android_bridge._container = container
        with patch.object(android_bridge, "_special_texture_entries", return_value=[
            (10, "Partículas de ambiente", b"entry", [object()])
        ]):
            result = android_bridge.delete_special_texture_entry(10)
        container.set_entry.assert_called_once_with(10, None)
        self.assertIn("eliminada", result)

    def test_delete_special_texture_entry_allows_barrier_like_pc(self):
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"entry")] * 21,
                                    set_entry=unittest.mock.Mock())
        android_bridge._container = container
        with patch.object(android_bridge, "_special_texture_entries", return_value=[
            (20, "Barrera del mapa", b"entry", [object()])
        ]):
            result = android_bridge.delete_special_texture_entry(20)
        container.set_entry.assert_called_once_with(20, None)
        self.assertIn("Barrera", result)

    def test_delete_relief_rejected_when_water_surface_uses_it(self):
        from app.core.BT3 import agua_BT3
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"entry") for _ in range(21)],
                                    set_entry=unittest.mock.Mock())
        android_bridge._container = container
        water = SimpleNamespace(superficies=[SimpleNamespace(relieve=True)])
        with patch.object(android_bridge, "_special_texture_entries", return_value=[
            (9, "Relieve", b"entry", [object()])
        ]), patch.object(agua_BT3, "parse", return_value=water):
            with self.assertRaisesRegex(ValueError, "Agua/Lava"):
                android_bridge.delete_special_texture_entry(9)
        container.set_entry.assert_not_called()

    def test_delete_relief_allowed_when_no_water_surface_uses_it(self):
        from app.core.BT3 import agua_BT3
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"entry") for _ in range(21)],
                                    set_entry=unittest.mock.Mock())
        android_bridge._container = container
        water = SimpleNamespace(superficies=[SimpleNamespace(relieve=False)])
        with patch.object(android_bridge, "_special_texture_entries", return_value=[
            (9, "Relieve", b"entry", [object()])
        ]), patch.object(agua_BT3, "parse", return_value=water):
            result = android_bridge.delete_special_texture_entry(9)
        container.set_entry.assert_called_once_with(9, None)
        self.assertIn("Relieve", result)

    def test_special_texture_library_lists_decodable_bt3_entries(self):
        import json
        from PIL import Image
        from app.core.BT3 import ctex_BT3
        texture = SimpleNamespace(width=8, height=8, n_colors=16, pix_size=32)
        image = Image.new("RGBA", (8, 8), (10, 20, 30, 255))
        container = SimpleNamespace(entries=[SimpleNamespace(data=b"entry") for _ in range(21)])
        android_bridge._format = "BT3"
        android_bridge._container = container
        with patch.object(ctex_BT3, "parse", return_value=[texture]), \
             patch.object(ctex_BT3, "decode", side_effect=lambda data, tex: (Image.new("RGBA", (8, 8), (10, 20, 30, 255)), None)):
            payload = json.loads(android_bridge.special_texture_library_payload())
        self.assertEqual(payload["format"], "BT3")
        self.assertTrue(any(item["preview"] for item in payload["textures"]))


    def test_select_all_collision_brushes_requires_edit_mode_and_selects_every_brush(self):
        android_bridge._collision_edit_mode = True
        android_bridge._collision_brushes = [object(), object(), object()]
        android_bridge._collision_selected = -1
        android_bridge._collision_selected_indices = set()
        with patch.object(android_bridge, "_collision_refresh_overlay") as refresh:
            result = android_bridge.select_all_collision_brushes()
        self.assertEqual(android_bridge._collision_selected_indices, {0, 1, 2})
        self.assertEqual(android_bridge._collision_selected, 0)
        refresh.assert_called_once()
        self.assertIn("3 piezas", result)

    def test_invert_collision_brush_selection_keeps_only_unselected_brushes(self):
        android_bridge._collision_edit_mode = True
        android_bridge._collision_brushes = [object(), object(), object(), object()]
        android_bridge._collision_selected = 1
        android_bridge._collision_selected_indices = {1, 2}
        with patch.object(android_bridge, "_collision_refresh_overlay") as refresh:
            result = android_bridge.invert_collision_brush_selection()
        self.assertEqual(android_bridge._collision_selected_indices, {0, 3})
        self.assertEqual(android_bridge._collision_selected, 0)
        refresh.assert_called_once()
        self.assertIn("2 piezas", result)

    def test_android_renderer_receives_bt3_utx_subgroup_assignments(self):
        from app.core.BT3 import bma3_BT3
        subgroup = SimpleNamespace(
            group=3, index=2, offset=128, utx_off=512,
        )
        cycle = SimpleNamespace(
            index=0, offset=512, kind=1, value=0.5, refs=[4, 5, 6],
        )
        parsed = SimpleNamespace(subgroups=[subgroup], utx=[cycle])
        renderer = SimpleNamespace(
            scene=None,
            set_texture_animations=unittest.mock.Mock(),
        )
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(data=b"map-data")
        android_bridge._renderer = renderer
        with patch.object(bma3_BT3, "parse", return_value=parsed) as parser:
            android_bridge._sync_texture_animations()
        parser.assert_called_once_with(b"map-data", load_vertices=False)
        renderer.set_texture_animations.assert_called_once_with([{
            "group": 3, "subgroup": 2, "kind": 1,
            "value": 0.5, "refs": [4, 5, 6],
        }])

    def test_save_texture_animations_uses_native_utx_writer(self):
        import json
        from app.core.BT3 import bma3_BT3
        subgroup = SimpleNamespace(offset=100, utx_off=0)
        parsed = SimpleNamespace(
            data=b"map-data", textures=[
                SimpleNamespace(width=32, height=32),
                SimpleNamespace(width=32, height=32),
            ],
            utx=[], subgroups=[subgroup], parts=[],
        )
        updated = SimpleNamespace(utx=[SimpleNamespace(index=0)])
        container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(data=b"map-data")
        android_bridge._container = container
        android_bridge._entry_index = 4
        payload = json.dumps({"cycles": [{
            "sourceIndex": -1, "kind": 1, "value": 0.5, "refs": [0, 1],
        }]})
        with patch.object(bma3_BT3, "parse", side_effect=[parsed, updated]), \
             patch.object(bma3_BT3, "escribir_utx", return_value=b"utx-edited") as writer:
            result = android_bridge.save_texture_animations(payload)
        writer.assert_called_once()
        self.assertEqual(writer.call_args.args[1], [{
            "kind": 1, "value": 0.5, "refs": [0, 1],
        }])
        container.set_entry.assert_called_once_with(4, b"utx-edited")
        self.assertIs(android_bridge._model, updated)
        self.assertIn("1 ciclos", result)

    def test_save_texture_animations_rejects_mismatched_frame_dimensions(self):
        import json
        from app.core.BT3 import bma3_BT3
        parsed = SimpleNamespace(
            data=b"map-data", textures=[
                SimpleNamespace(width=32, height=32),
                SimpleNamespace(width=64, height=32),
            ],
            utx=[], subgroups=[], parts=[],
        )
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(data=b"map-data")
        android_bridge._container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._entry_index = 2
        with patch.object(bma3_BT3, "parse", return_value=parsed), \
             patch.object(bma3_BT3, "escribir_utx") as writer:
            with self.assertRaisesRegex(ValueError, "mismas dimensiones"):
                android_bridge.save_texture_animations(json.dumps({"cycles": [{
                    "sourceIndex": -1, "kind": 1, "value": 0.5, "refs": [0, 1],
                }]}))
        writer.assert_not_called()

    def test_save_texture_animations_remaps_existing_subgroup_assignments(self):
        import json
        from app.core.BT3 import bma3_BT3
        subgroup = SimpleNamespace(offset=100, utx_off=500)
        parsed = SimpleNamespace(
            data=b"map-data", textures=[SimpleNamespace(width=32, height=32)],
            utx=[SimpleNamespace(index=0, offset=500)],
            subgroups=[subgroup], parts=[],
        )
        updated = SimpleNamespace(utx=[])
        android_bridge._format = "BT3"
        android_bridge._model = SimpleNamespace(data=b"map-data")
        android_bridge._container = SimpleNamespace(set_entry=unittest.mock.Mock())
        android_bridge._entry_index = 2
        payload = json.dumps({"cycles": []})
        with patch.object(bma3_BT3, "parse", side_effect=[parsed, updated]), \
             patch.object(bma3_BT3, "escribir_utx", return_value=b"no-utx") as writer:
            android_bridge.save_texture_animations(payload)
        self.assertEqual(writer.call_args.args[2], {100: None})


if __name__ == "__main__":
    unittest.main()


    def test_export_texture_archive_writes_each_decodable_texture_as_png(self):
        import zipfile
        from PIL import Image
        from app.core import textures as texture_codec
        textures = [
            SimpleNamespace(width=8, height=8, n_colors=16),
            SimpleNamespace(width=16, height=8, n_colors=16),
        ]
        android_bridge._model = SimpleNamespace(textures=textures, data=b"map")
        android_bridge._format = "TTT"
        with ExitStack() as stack:
            stack.enter_context(patch.object(texture_codec, "check", return_value=[]))
            stack.enter_context(patch.object(
                texture_codec, "decode",
                side_effect=lambda data, tex: (Image.new("RGBA", (tex.width, tex.height)), None),
            ))
            with __import__("tempfile").TemporaryDirectory() as directory:
                path = __import__("os").path.join(directory, "textures.zip")
                result = android_bridge.export_texture_archive(path)
                with zipfile.ZipFile(path) as archive:
                    self.assertEqual(archive.namelist(), ["textura_001.png", "textura_002.png"])
                    self.assertTrue(archive.read("textura_001.png").startswith(b"\x89PNG"))
        self.assertIn("2 texturas exportadas", result)
