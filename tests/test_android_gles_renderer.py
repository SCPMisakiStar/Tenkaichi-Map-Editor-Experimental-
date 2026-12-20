import unittest
from types import SimpleNamespace

import numpy as np

from app.viewer3d.android_renderer import GLES3Renderer, OrbitCamera


class FakeGLES3:
    def __init__(self):
        self._next = 1
        self.draw_calls = []

    def __getattr__(self, name):
        if name.startswith("GL_"):
            return abs(hash(name)) % 10000 + 1
        if name in ("glGetShaderiv", "glGetProgramiv"):
            return lambda *args: True
        if name == "glGetUniformLocation":
            return lambda *args: self._new_id()
        if name.startswith("glGen"):
            return lambda *args: self._new_id()
        if name == "glDrawElements":
            return lambda *args: self.draw_calls.append(args)
        if name == "glDrawArrays":
            return lambda *args: None
        if name == "glGetShaderInfoLog" or name == "glGetProgramInfoLog":
            return lambda *args: ""
        return lambda *args, **kwargs: None

    def _new_id(self):
        value = self._next
        self._next += 1
        return value


class OrbitCameraTests(unittest.TestCase):
    def test_projection_is_finite(self):
        camera = OrbitCamera(distance=25)
        matrix = camera.view_projection(800, 600, radius=10)
        self.assertEqual(matrix.shape, (4, 4))
        self.assertTrue(np.isfinite(matrix).all())

    def test_touch_controls_keep_camera_valid(self):
        camera = OrbitCamera(distance=25)
        camera.orbit(20, -10)
        camera.pan(4, 3, 600)
        camera.zoom(120)
        self.assertGreater(camera.distance, 0)
        self.assertTrue(np.isfinite(camera.target).all())


class GLESRendererTests(unittest.TestCase):
    def test_overlay_upload_is_safe_before_a_scene_is_loaded(self):
        renderer = GLES3Renderer(FakeGLES3())
        renderer._upload_lines()
        self.assertEqual(renderer.line_vbo, 0)
        self.assertEqual(renderer.line_vao, 0)

    def test_renderer_uploads_and_draws_scene_without_qt_or_pyopengl(self):
        gl = FakeGLES3()
        renderer = GLES3Renderer(gl, 640, 480)
        draw = SimpleNamespace(alpha=False, tex=-1, start=0, count=3,
                               center=(0.0, 0.0, 0.0))
        scene = SimpleNamespace(
            vertices=np.zeros((3, 9), dtype=np.float32),
            indices=np.array([0, 1, 2], dtype=np.uint32),
            draws=[draw],
            images=[],
            grid_lines=None,
            coll_lines=None,
            limit_lines=None,
            center=(0.0, 0.0, 0.0),
            radius=2.0,
            ganancia=1.0,
        )
        renderer.set_scene(scene)
        renderer.render()
        self.assertEqual(len(gl.draw_calls), 1)
        renderer.release()


if __name__ == "__main__":
    unittest.main()
