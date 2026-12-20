import unittest
from types import SimpleNamespace

from app import android_bridge


class AndroidEditorBridgeTests(unittest.TestCase):
    def setUp(self):
        self.previous = (
            android_bridge._model,
            android_bridge._format,
            android_bridge._selected_part,
        )
        android_bridge._model = SimpleNamespace(parts=[
            SimpleNamespace(group=1, tex_index=0),
            SimpleNamespace(group=2, tex_index=1),
        ], textures=[object(), object()])
        android_bridge._format = "TTT"
        android_bridge._selected_part = 0

    def tearDown(self):
        (android_bridge._model,
         android_bridge._format,
         android_bridge._selected_part) = self.previous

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


if __name__ == "__main__":
    unittest.main()
