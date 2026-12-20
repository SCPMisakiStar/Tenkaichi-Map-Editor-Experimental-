import unittest

import numpy as np

from app.viewer3d import camera, picking, scene
from app.viewer3d import shaders_es


class CameraMatrixTests(unittest.TestCase):
    def test_perspective_matrix_is_finite(self):
        matrix = camera.perspective(50.0, 16.0 / 9.0, 0.1, 5000.0)
        self.assertEqual(matrix.shape, (4, 4))
        self.assertTrue(np.isfinite(matrix).all())
        self.assertEqual(float(matrix[3, 2]), -1.0)

    def test_orthographic_matrix_is_finite(self):
        matrix = camera.ortho(10.0, 2.0, 0.1, 100.0)
        self.assertEqual(matrix.shape, (4, 4))
        self.assertTrue(np.isfinite(matrix).all())

    def test_look_at_maps_eye_to_origin(self):
        matrix = camera.look_at((0, 0, 5), (0, 0, 0), (0, 1, 0))
        eye = matrix @ np.array([0, 0, 5, 1], dtype=np.float32)
        np.testing.assert_allclose(eye, np.array([0, 0, 0, 1], dtype=np.float32), atol=1e-6)


class AndroidViewerCompatibilityTests(unittest.TestCase):
    def test_cpu_scene_and_picking_modules_import(self):
        self.assertTrue(callable(scene.build))
        self.assertTrue(callable(picking.ray_from_screen))

    def test_es_shaders_use_es_300_and_precision(self):
        for source in (
            shaders_es.MESH_VERTEX,
            shaders_es.MESH_FRAGMENT,
            shaders_es.LINE_VERTEX,
            shaders_es.LINE_FRAGMENT,
        ):
            self.assertTrue(source.startswith("#version 300 es"))
            self.assertIn("precision highp float;", source)


if __name__ == "__main__":
    unittest.main()
