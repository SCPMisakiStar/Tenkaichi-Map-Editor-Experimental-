import unittest
from types import SimpleNamespace

from app import android_bridge


class AndroidEditorBridgeTests(unittest.TestCase):
    def setUp(self):
        self.previous = (
            android_bridge._model,
            android_bridge._format,
            android_bridge._selected_part,
            android_bridge._renderer,
        )
        android_bridge._model = SimpleNamespace(parts=[
            SimpleNamespace(group=1, index=0, tex_index=0),
            SimpleNamespace(group=2, index=1, tex_index=1),
        ], textures=[object(), object()])
        android_bridge._format = "TTT"
        android_bridge._selected_part = 0
        self.renderer = SimpleNamespace(
            scene=SimpleNamespace(center=(0, 0, 0), radius=10),
            camera=SimpleNamespace(target=None, distance=1, yaw=0, pitch=0,
                                   orthographic=False),
            initialized=False, show_grid=True, show_collision=True,
            show_textures=True, show_vertex_colors=True, backface_cull=False,
        )
        android_bridge._renderer = self.renderer

    def tearDown(self):
        (android_bridge._model, android_bridge._format,
         android_bridge._selected_part, android_bridge._renderer) = self.previous

    def test_editor_status_reports_selected_part_and_texture(self):
        status = android_bridge.editor_status()
        self.assertIn("Parte 1/2", status)
        self.assertIn("Grupo 1", status)
        self.assertIn("1/2", status)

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
        self.renderer.hidden_parts = set()
        self.assertIn("oculta", android_bridge.toggle_selected_visibility())
        self.assertIn((1, 0), self.renderer.hidden_parts)
        self.assertIn("visible", android_bridge.toggle_selected_visibility())
        self.assertNotIn((1, 0), self.renderer.hidden_parts)

    def test_focus_selected_uses_part_bounds(self):
        draw = SimpleNamespace(part=SimpleNamespace(group=1, index=0),
                               center=(2, 3, 4), radius=5)
        self.renderer.scene = SimpleNamespace(draws=[draw], center=(0, 0, 0), radius=10)
        self.renderer.selected_part_key = (1, 0)
        self.assertIn("enfocada", android_bridge.focus_selected())
        self.assertEqual(tuple(self.renderer.camera.target), (2, 3, 4))
        self.assertEqual(self.renderer.camera.distance, 15.0)

    def test_reset_camera_uses_scene_bounds(self):
        self.assertEqual(android_bridge.reset_camera(), "Cámara centrada.")
        self.assertEqual(self.renderer.camera.distance, 28.0)
        self.assertEqual(self.renderer.camera.yaw, -0.9)
        self.assertEqual(self.renderer.camera.pitch, 0.45)


if __name__ == "__main__":
    unittest.main()
