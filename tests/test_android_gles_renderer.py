import unittest
import math
from types import SimpleNamespace

import numpy as np

from app.viewer3d.android_renderer import GLES3Renderer, OrbitCamera


class AndroidGLESApiTests(unittest.TestCase):
    def test_line_width_is_exposed_by_android_gles_binding(self):
        from app.android_gles_api import AndroidGLES3
        api = AndroidGLES3.__new__(AndroidGLES3)
        calls = []
        api._fn = lambda name, restype, argtypes: (
            lambda width: calls.append((name, restype, argtypes, width))
        )
        api.glLineWidth(3.0)
        self.assertEqual(len(calls), 1)
        name, restype, argtypes, width = calls[0]
        self.assertEqual(name, "glLineWidth")
        self.assertIsNone(restype)
        self.assertEqual(argtypes, [AndroidGLES3._FLOAT])
        self.assertEqual(width, 3.0)




class FakeGLES3:
    def __init__(self):
        self._next = 1
        self.draw_calls = []
        self.uniform4_calls = []
        self.array_draw_calls = []
        self.line_width_calls = []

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
            return lambda *args: self.array_draw_calls.append(
                (args, self.uniform4_calls[-1] if self.uniform4_calls else None)
            )
        if name == "glUniform4f":
            return lambda *args: self.uniform4_calls.append(tuple(args[1:]))
        if name == "glLineWidth":
            return lambda width: self.line_width_calls.append(float(width))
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
    def test_renderer_collects_pending_gl_errors(self):
        class ErrorGLES(FakeGLES3):
            def __init__(self):
                super().__init__()
                self.errors = [0x0502, 0]

            def __getattr__(self, name):
                if name == "glGetError":
                    return lambda: self.errors.pop(0) if self.errors else 0
                return super().__getattr__(name)

        renderer = GLES3Renderer(ErrorGLES())
        errors = renderer.check_gl_errors("test-stage")
        self.assertEqual(len(errors), 1)
        self.assertIn("GL_INVALID_OPERATION", errors[0])
        self.assertIn("test-stage", errors[0])

    def test_renderer_does_not_crash_when_provider_omits_gl_line_width(self):
        class MinimalGLES(FakeGLES3):
            def __getattr__(self, name):
                if name == "glLineWidth":
                    raise AttributeError(name)
                return super().__getattr__(name)

        gl = MinimalGLES()
        renderer = GLES3Renderer(gl, 640, 480)
        self.assertFalse(renderer._set_line_width(3.0))
        scene = SimpleNamespace(
            vertices=np.array([
                [-1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [0.0, 1.0, 0.0, 0, 0, 0, 0, 0, 0],
            ], dtype=np.float32),
            indices=np.array([0, 1, 2], dtype=np.uint32),
            draws=[], images=[], grid_lines=None, coll_lines=None,
            limit_lines=None, center=(0.0, 0.0, 0.0), radius=2.0,
            ganancia=1.0,
        )
        renderer.set_scene(scene)
        renderer.render()
        renderer.release()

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
            vertices=np.array([
                [-1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [0.0, 1.0, 0.0, 0, 0, 0, 0, 0, 0],
            ], dtype=np.float32),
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



class WaterRendererTests(unittest.TestCase):
    def test_water_tints_store_surface_and_relief_colors(self):
        renderer = GLES3Renderer(FakeGLES3())
        renderer.set_water_tints((0.1, 0.4, 0.8), (0.7, 0.2, 0.05))
        self.assertEqual(renderer.water_tints["superficie"], (0.1, 0.4, 0.8))
        self.assertEqual(renderer.water_tints["relieve"], (0.7, 0.2, 0.05))

    def test_water_hit_test_selects_triangle_under_viewport_center(self):
        renderer = GLES3Renderer(FakeGLES3(), 640, 480)
        renderer.scene = SimpleNamespace(radius=4.0)
        water = np.zeros((3, 9), dtype=np.float32)
        water[:, :3] = np.array([
            [-2.0, -2.0, 0.0],
            [2.0, -2.0, 0.0],
            [0.0, 2.0, 0.0],
        ], dtype=np.float32)
        renderer.set_water([{"datos": water, "img": None, "vel": (0, 0),
                             "relieve": False}], [])
        self.assertEqual(renderer.water_hit_test(320, 240), 0)
        renderer.set_water_selection([0, 4])
        self.assertEqual(renderer.water_selected, {0})

    def test_water_gizmo_mode_tracks_selected_layers(self):
        renderer = GLES3Renderer(FakeGLES3())
        renderer.set_water([{"datos": np.zeros((3, 9), dtype=np.float32)}], [])
        renderer.set_water_selection([0])
        renderer.set_water_transform_mode("move")
        self.assertTrue(renderer.water_transform_active)
        self.assertEqual(renderer.transform_mode, "move")
        renderer.set_water_transform_mode(None)
        self.assertFalse(renderer.water_transform_active)
        self.assertIsNone(renderer.transform_mode)

    def test_water_mesh_is_uploaded_and_drawn_with_animated_uvs(self):
        gl = FakeGLES3()
        renderer = GLES3Renderer(gl, 640, 480)
        scene = SimpleNamespace(
            vertices=np.array([
                [-1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [0.0, 1.0, 0.0, 0, 0, 0, 0, 0, 0],
            ], dtype=np.float32),
            indices=np.array([0, 1, 2], dtype=np.uint32),
            draws=[], images=[], grid_lines=None, coll_lines=None,
            limit_lines=None, center=(0.0, 0.0, 0.0), radius=2.0,
            ganancia=1.0,
        )
        renderer.set_scene(scene)
        water_vertices = np.zeros((3, 9), dtype=np.float32)
        water_vertices[:, 0:3] = np.array([
            [-1.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]
        ], dtype=np.float32)
        water_vertices[:, 3:5] = 0.25
        water_vertices[:, 5:9] = 1.0
        renderer.set_water([{
            "datos": water_vertices,
            "img": None,
            "vel": (0.01, 0.02),
            "relieve": False,
        }], [])
        renderer.render()
        self.assertTrue(any(call[0][2] == 3 for call in gl.array_draw_calls))
        self.assertNotEqual(renderer.water_vbo, 0)
        renderer.release()
        self.assertEqual(renderer.water_vbo, 0)
        self.assertEqual(renderer.water_vao, 0)

class TextureAnimationRendererTests(unittest.TestCase):
    def setUp(self):
        self.renderer = GLES3Renderer(FakeGLES3())
        self.draw = SimpleNamespace(
            part=SimpleNamespace(group=2, subgroup=1),
            tex=3, alpha=False,
        )

    def test_loop_animation_advances_through_texture_indices(self):
        self.renderer.set_texture_animations([{
            "group": 2, "subgroup": 1, "kind": 1,
            "value": 4.0, "refs": [3, 4, 5],
        }])
        animation = self.renderer.texture_animations[(2, 1)]
        animation["started"] = 10.0
        self.assertEqual(self.renderer._animated_texture_index(self.draw, 10.0), 3)
        self.assertEqual(self.renderer._animated_texture_index(self.draw, 11.1), 4)
        self.assertEqual(self.renderer._animated_texture_index(self.draw, 12.1), 5)
        self.assertEqual(self.renderer._animated_texture_index(self.draw, 13.1), 3)

    def test_boomerang_animation_reverses_without_repeating_end_frames(self):
        self.renderer.set_texture_animations([{
            "group": 2, "subgroup": 1, "kind": 0,
            "value": 4.0, "refs": [3, 4, 5],
        }])
        animation = self.renderer.texture_animations[(2, 1)]
        animation["started"] = 20.0
        observed = [
            self.renderer._animated_texture_index(self.draw, 20.0 + step)
            for step in range(6)
        ]
        self.assertEqual(observed, [3, 4, 5, 4, 3, 4])

    def test_unassigned_subgroups_keep_their_original_texture(self):
        self.renderer.set_texture_animations([{
            "group": 7, "subgroup": 0, "kind": 1,
            "value": 4.0, "refs": [8, 9],
        }])
        self.assertEqual(self.renderer._animated_texture_index(self.draw, 100.0), 3)

    def test_animation_alpha_is_considered_for_transparent_pass(self):
        self.renderer.scene = SimpleNamespace(tex_alpha=[False, False, True])
        self.renderer.set_texture_animations([{
            "group": 2, "subgroup": 1, "kind": 1,
            "value": 4.0, "refs": [0, 2],
        }])
        self.assertTrue(self.renderer._draw_uses_alpha(self.draw))


class LightingGizmoInteractionTests(unittest.TestCase):
    def setUp(self):
        self.renderer = GLES3Renderer(FakeGLES3(), 800, 600)
        self.renderer.scene = SimpleNamespace(radius=10.0)
        self.renderer.set_lighting_gizmo((0.0, 0.0, 0.0))
        center = np.array([0.0, 0.0, 0.0], dtype=np.float32)
        endpoints = {
            0: np.array([2.0, 0.0, 0.0], dtype=np.float32),
            1: np.array([0.0, 2.0, 0.0], dtype=np.float32),
            2: np.array([0.0, 0.0, 2.0], dtype=np.float32),
        }
        self.renderer._lighting_gizmo_axis_segments = {
            axis: (center.copy(), endpoint.copy())
            for axis, endpoint in endpoints.items()
        }
        self.screen = {
            (0.0, 0.0, 0.0): np.array([400.0, 300.0], dtype=np.float32),
            (2.0, 0.0, 0.0): np.array([520.0, 300.0], dtype=np.float32),
            (0.0, 2.0, 0.0): np.array([400.0, 180.0], dtype=np.float32),
            (0.0, 0.0, 2.0): np.array([280.0, 300.0], dtype=np.float32),
        }
        self.renderer._project_gizmo_point = lambda point: self.screen[
            tuple(float(v) for v in point)
        ].copy()

    def test_light_gizmo_hit_tests_each_axis(self):
        self.assertEqual(self.renderer.lighting_gizmo_hit_test(460, 300), 0)
        self.assertEqual(self.renderer.lighting_gizmo_hit_test(400, 240), 1)
        self.assertEqual(self.renderer.lighting_gizmo_hit_test(340, 300), 2)
        self.assertEqual(self.renderer.lighting_gizmo_hit_test(100, 100), -1)

    def test_light_gizmo_drag_converts_screen_delta_to_world_axis(self):
        values = self.renderer.lighting_gizmo_drag_values(
            0, (400.0, 300.0), (460.0, 300.0)
        )
        self.assertAlmostEqual(values[0], 1.0, places=5)
        self.assertEqual(values[1:], (0.0, 0.0))

    def test_clearing_light_gizmo_removes_its_center(self):
        self.renderer.set_lighting_gizmo(None)
        self.assertIsNone(self.renderer.lighting_gizmo_center)


class GizmoInteractionTests(unittest.TestCase):
    def setUp(self):
        self.renderer = GLES3Renderer(FakeGLES3(), 800, 600)
        self.renderer.transform_mode = "move"
        self.renderer._gizmo_center = np.array([0.0, 0.0, 0.0], dtype=np.float32)
        self.endpoints = {
            0: np.array([1.0, 0.0, 0.0], dtype=np.float32),
            1: np.array([0.0, 1.0, 0.0], dtype=np.float32),
            2: np.array([0.0, 0.0, 1.0], dtype=np.float32),
        }
        self.screen = {
            (0.0, 0.0, 0.0): np.array([400.0, 300.0], dtype=np.float32),
            (1.0, 0.0, 0.0): np.array([520.0, 300.0], dtype=np.float32),
            (0.0, 1.0, 0.0): np.array([400.0, 180.0], dtype=np.float32),
            (0.0, 0.0, 1.0): np.array([280.0, 300.0], dtype=np.float32),
        }
        self.renderer._gizmo_axis_segments = {
            axis: (self.renderer._gizmo_center.copy(), endpoint.copy())
            for axis, endpoint in self.endpoints.items()
        }
        self.renderer._project_gizmo_point = lambda point: self.screen[
            tuple(float(v) for v in point)
        ].copy()

    def test_red_green_blue_axes_are_individually_hit_testable(self):
        self.assertEqual(self.renderer.gizmo_hit_test(460, 300), 0)
        self.assertEqual(self.renderer.gizmo_hit_test(400, 240), 1)
        self.assertEqual(self.renderer.gizmo_hit_test(340, 300), 2)

    def test_all_nine_axis_and_transform_mode_combinations(self):
        for mode in ("move", "rotate", "scale"):
            self.renderer.transform_mode = mode
            for axis in range(3):
                center = np.array([400.0, 300.0], dtype=np.float32)
                endpoint = self.screen[tuple(float(v) for v in self.endpoints[axis])]
                if mode == "rotate":
                    vector = endpoint - center
                    angle = math.radians(25.0)
                    rotation = np.array([
                        [math.cos(angle), -math.sin(angle)],
                        [math.sin(angle), math.cos(angle)],
                    ], dtype=np.float32)
                    start_xy = endpoint
                    end_xy = center + rotation @ vector
                elif mode == "scale":
                    direction = (endpoint - center)
                    direction /= np.linalg.norm(direction)
                    start_xy = center
                    end_xy = center + direction * 20.0
                else:
                    direction = (endpoint - center)
                    direction /= np.linalg.norm(direction)
                    start_xy = center
                    end_xy = center + direction * 20.0

                values = self.renderer.gizmo_drag_values(
                    axis, start_xy, end_xy
                )
                self.assertEqual(len(values), 3)
                for component, value in enumerate(values):
                    if mode == "scale":
                        if component == axis:
                            self.assertGreater(value, 1.0)
                        else:
                            self.assertEqual(value, 1.0)
                    else:
                        if component == axis:
                            self.assertNotAlmostEqual(value, 0.0, places=4)
                        else:
                            self.assertEqual(value, 0.0)

    def test_move_drag_uses_signed_direction_on_each_axis(self):
        self.renderer.transform_mode = "move"
        for axis in range(3):
            center = np.array([400.0, 300.0], dtype=np.float32)
            endpoint = self.screen[tuple(float(v) for v in self.endpoints[axis])]
            direction = endpoint - center
            direction /= np.linalg.norm(direction)
            positive = self.renderer.gizmo_drag_values(
                axis, center, center + direction * 15.0
            )
            negative = self.renderer.gizmo_drag_values(
                axis, center, center - direction * 15.0
            )
            self.assertGreater(positive[axis], 0.0)
            self.assertLess(negative[axis], 0.0)


    def test_gizmo_renders_all_three_axes_with_rgb_axis_colors(self):
        gl = FakeGLES3()
        renderer = GLES3Renderer(gl, 640, 480)
        part = SimpleNamespace(group=1, index=0)
        draw = SimpleNamespace(
            part=part, alpha=False, tex=-1, start=0, count=3,
            center=(0.0, 0.0, 0.0), radius=1.0,
        )
        scene = SimpleNamespace(
            vertices=np.array([
                [-1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [1.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0],
                [0.0, 1.0, 0.0, 0, 0, 0, 0, 0, 0],
            ], dtype=np.float32),
            indices=np.array([0, 1, 2], dtype=np.uint32),
            draws=[draw], images=[], grid_lines=None, coll_lines=None,
            limit_lines=None, center=(0.0, 0.0, 0.0), radius=2.0,
            ganancia=1.0,
        )
        renderer.selected_part_keys = {(1, 0)}
        renderer.transform_mode = "move"
        renderer.set_scene(scene)
        renderer.render()
        axis_lengths = [
            float(np.linalg.norm(end - start))
            for start, end in renderer._gizmo_axis_segments.values()
        ]
        self.assertEqual(len(axis_lengths), 3)
        for length in axis_lengths:
            self.assertAlmostEqual(length, 1.44, places=4)
        self.assertIn(3.0, gl.line_width_calls)
        self.assertEqual(gl.line_width_calls[-1], 1.0)
        rendered_colors = [
            color for _, color in gl.array_draw_calls if color is not None
        ]
        expected = {
            (1.0, 0.12, 0.12, 1.0),
            (0.12, 1.0, 0.22, 1.0),
            (0.18, 0.42, 1.0, 1.0),
        }
        self.assertTrue(expected.issubset(set(rendered_colors)))
        renderer.release()


if __name__ == "__main__":
    unittest.main()
