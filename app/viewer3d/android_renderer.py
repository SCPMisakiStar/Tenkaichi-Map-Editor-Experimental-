"""Minimal OpenGL ES 3 renderer for the shared Tenkaichi map scene.

The Android UI/framework owns the EGL context and passes a GLES 3 function
provider to this class. No Qt or PyOpenGL imports are performed here.
"""
from __future__ import annotations

import ctypes
import math
import time
import numpy as np

from . import camera, shaders_es


class OrbitCamera:
    """Small touch-friendly orbit camera, independent of any UI framework."""

    def __init__(self, target=(0.0, 0.0, 0.0), distance=100.0):
        self.target = np.asarray(target, dtype=np.float32)
        self.distance = max(float(distance), 0.01)
        self.yaw = -0.9
        self.pitch = 0.45
        self.fov = 50.0
        self.orthographic = False

    def eye(self):
        cp = math.cos(self.pitch)
        direction = np.array(
            [cp * math.cos(self.yaw), cp * math.sin(self.yaw),
             math.sin(self.pitch)], dtype=np.float32
        )
        return self.target + direction * self.distance

    def view_projection(self, width, height, radius=1.0):
        aspect = max(float(width), 1.0) / max(float(height), 1.0)
        far = max(self.distance + float(radius) * 3.0, 100.0)
        if self.orthographic:
            projection = camera.ortho(max(self.distance * 0.5, 0.01),
                                      aspect, -far, far)
        else:
            near = max(0.01, min(self.distance * 0.001, far / 10000.0))
            projection = camera.perspective(self.fov, aspect, near, far)
        # The desktop renderer uploads this transposed representation with
        # GL_FALSE; preserve that memory convention for GLES.
        return (projection @ camera.look_at(
            self.eye(), self.target, (0.0, 0.0, 1.0)
        )).T.copy()

    def orbit(self, dx, dy, sensitivity=0.008):
        # Natural touch direction: drag right rotates the view to the right.
        self.yaw -= float(dx) * sensitivity
        self.pitch = max(-1.52, min(1.52, self.pitch + float(dy) * sensitivity))

    def zoom(self, delta, sensitivity=0.0015):
        self.distance = max(0.05, min(1.0e7,
            self.distance * math.exp(-float(delta) * sensitivity)))

    def pan(self, dx, dy, viewport_height):
        eye = self.eye()
        forward = self.target - eye
        forward /= max(float(np.linalg.norm(forward)), 1.0e-8)
        right = np.cross(forward, np.array([0.0, 0.0, 1.0], dtype=np.float32))
        right /= max(float(np.linalg.norm(right)), 1.0e-8)
        up = np.cross(right, forward)
        scale = (2.0 * self.distance * math.tan(math.radians(self.fov) * 0.5)
                 / max(float(viewport_height), 1.0))
        self.target += right * (-float(dx) * scale) + up * (float(dy) * scale)


class GLES3Renderer:
    """Draws scene.build() output using an injected OpenGL ES 3 API object.

    Call initialize() and all other GL methods while the Android EGL context
    is current. Call release() before destroying that context.
    """

    def __init__(self, gl, width=1, height=1):
        self.gl = gl
        self.width = max(1, int(width))
        self.height = max(1, int(height))
        self.scene = None
        self.camera = OrbitCamera()
        self.program = 0
        self.line_program = 0
        self.vao = 0
        self.vbo = 0
        self.ibo = 0
        self.line_vao = 0
        self.line_vbo = 0
        self.textures = []
        self.texture_animations = {}
        self.water_layers = []
        self.water_normals = []
        self.water_vao = 0
        self.water_vbo = 0
        self.water_textures = []
        self.water_normal_textures = []
        self.water_runs = []
        self.water_selected = set()
        self.water_transform_active = False
        self.water_dirty = False
        self.water_started_at = time.monotonic()
        self.water_tints = {"superficie": (1.0, 1.0, 1.0), "relieve": (0.3, 0.3, 0.3)}
        self.white_texture = 0
        self.uniforms = {}
        self.line_uniforms = {}
        self.initialized = False
        self.show_grid = True
        self.show_textures = True
        self.show_vertex_colors = True
        self.show_collision = True
        self.wireframe = False
        self.backface_cull = False
        self.selected_part_key = None
        self.selected_part_keys = set()
        self.hidden_parts = set()
        self.transform_mode = None
        self._gizmo_center = None
        self._gizmo_axis_segments = {}
        self.lighting_gizmo_center = None
        self._lighting_gizmo_axis_segments = {}
        self._lighting_gizmo_line_indices = {}
        self.collision_brush_lines = None
        self.selected_collision_brush_lines = None
        self.vertex_edit_lines = None
        self.selected_vertex_edit_lines = None
        self.unselected_vertex_edit_lines = None
        self._vertex_edit_line_index = None
        self._vertex_edge_line_index = None
        self._selected_vertex_edit_line_index = None

    def _compile_program(self, vertex_source, fragment_source):
        gl = self.gl
        shaders = []
        for source, shader_type in (
            (vertex_source, gl.GL_VERTEX_SHADER),
            (fragment_source, gl.GL_FRAGMENT_SHADER),
        ):
            shader = gl.glCreateShader(shader_type)
            gl.glShaderSource(shader, source)
            gl.glCompileShader(shader)
            if not gl.glGetShaderiv(shader, gl.GL_COMPILE_STATUS):
                log = gl.glGetShaderInfoLog(shader)
                raise RuntimeError("GLES shader compilation failed: " +
                                   str(log))
            shaders.append(shader)
        program = gl.glCreateProgram()
        for shader in shaders:
            gl.glAttachShader(program, shader)
        gl.glLinkProgram(program)
        for shader in shaders:
            gl.glDeleteShader(shader)
        if not gl.glGetProgramiv(program, gl.GL_LINK_STATUS):
            raise RuntimeError("GLES program link failed: " +
                               str(gl.glGetProgramInfoLog(program)))
        return program

    def initialize(self):
        if self.initialized:
            return
        gl = self.gl
        self.program = self._compile_program(
            shaders_es.MESH_VERTEX, shaders_es.MESH_FRAGMENT
        )
        self.line_program = self._compile_program(
            shaders_es.LINE_VERTEX, shaders_es.LINE_FRAGMENT
        )
        names = ("uMVP", "uTex", "uTint", "uUseTex", "uUseCol",
                 "uUseAlpha", "uGanancia", "uUseFade", "uEye", "uFade",
                 "uOffset", "uUV")
        self.uniforms = {name: gl.glGetUniformLocation(self.program, name)
                         for name in names}
        self.line_uniforms = {
            name: gl.glGetUniformLocation(self.line_program, name)
            for name in ("uMVP", "uColor", "uPointSize")
        }
        gl.glEnable(gl.GL_DEPTH_TEST)
        gl.glDepthFunc(gl.GL_LEQUAL)
        gl.glClearColor(0.035, 0.04, 0.05, 1.0)
        self.white_texture = gl.glGenTextures(1)
        gl.glBindTexture(gl.GL_TEXTURE_2D, self.white_texture)
        gl.glTexImage2D(gl.GL_TEXTURE_2D, 0, gl.GL_RGBA, 1, 1, 0,
                        gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, bytes((255, 255, 255, 255)))
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_MIN_FILTER, gl.GL_NEAREST)
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_MAG_FILTER, gl.GL_NEAREST)
        self.initialized = True
        if self.scene is not None:
            self._upload_scene()

    def set_scene(self, scene):
        """Set a scene produced by app.viewer3d.scene.build()."""
        self.scene = scene
        if scene is not None:
            self.camera.target = np.asarray(scene.center, dtype=np.float32)
            self.camera.distance = max(float(scene.radius) * 2.8, 1.0)
        if self.initialized:
            self._upload_scene()

    def resize(self, width, height):
        self.width, self.height = max(1, int(width)), max(1, int(height))
        if self.initialized:
            self.gl.glViewport(0, 0, self.width, self.height)

    def set_texture_animations(self, animations):
        """Instala las asignaciones UTX BT3 por grupo/subgrupo."""
        now = time.monotonic()
        updated = {}
        for item in animations or ():
            try:
                key = (int(item["group"]), int(item["subgroup"]))
                refs = tuple(int(ref) for ref in item.get("refs", ()))
                kind = int(item.get("kind", 1))
                duration = float(item.get("value", 0.5)) * 0.25
                if not refs or kind not in (0, 1) or not math.isfinite(duration):
                    continue
                if duration <= 0:
                    continue
                previous = self.texture_animations.get(key)
                signature = (refs, kind, duration)
                started = previous["started"] if previous and previous["signature"] == signature else now
                updated[key] = {
                    "refs": refs, "kind": kind, "duration": duration,
                    "signature": signature, "started": started,
                }
            except (KeyError, TypeError, ValueError, OverflowError):
                continue
        self.texture_animations = updated

    @staticmethod
    def _animation_frame(animation, now):
        refs = animation["refs"]
        count = len(refs)
        if count <= 1:
            return refs[0] if count else -1
        duration = max(float(animation["duration"]), 0.001)
        step = int(max(0.0, now - animation["started"]) / duration)
        if animation["kind"] == 1:
            frame = step % count
        else:
            period = 2 * count - 2
            position = step % period
            frame = position if position < count else period - position
        return refs[frame]

    def _animated_texture_index(self, draw, now=None):
        part = getattr(draw, "part", None)
        if part is None:
            return int(draw.tex)
        key = (getattr(part, "group", None), getattr(part, "subgroup", None))
        animation = self.texture_animations.get(key)
        if animation is None:
            return int(draw.tex)
        return self._animation_frame(animation, time.monotonic() if now is None else now)

    def _draw_uses_alpha(self, draw):
        if bool(draw.alpha):
            return True
        part = getattr(draw, "part", None)
        if part is None:
            return False
        animation = self.texture_animations.get((
            getattr(part, "group", None), getattr(part, "subgroup", None)
        ))
        if animation is None or self.scene is None:
            return False
        return any(
            0 <= index < len(self.scene.tex_alpha) and self.scene.tex_alpha[index]
            for index in animation["refs"]
        )

    def _upload_texture(self, image):
        gl = self.gl
        if image is None:
            return 0
        rgba = np.asarray(image.convert("RGBA"), dtype=np.uint8)
        height, width = rgba.shape[:2]
        texture = gl.glGenTextures(1)
        gl.glBindTexture(gl.GL_TEXTURE_2D, texture)
        gl.glPixelStorei(gl.GL_UNPACK_ALIGNMENT, 1)
        gl.glTexImage2D(gl.GL_TEXTURE_2D, 0, gl.GL_RGBA, width, height, 0,
                        gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, rgba.tobytes())
        gl.glGenerateMipmap(gl.GL_TEXTURE_2D)
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_WRAP_S, gl.GL_REPEAT)
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_WRAP_T, gl.GL_REPEAT)
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_MIN_FILTER,
                           gl.GL_LINEAR_MIPMAP_LINEAR)
        gl.glTexParameteri(gl.GL_TEXTURE_2D, gl.GL_TEXTURE_MAG_FILTER,
                           gl.GL_LINEAR)
        return texture


    def set_water(self, layers, normals=None):
        """Instala las capas MDL3 ya decodificadas por agua_BT3."""
        self.water_layers = list(layers or ())
        self.water_selected = {
            i for i in self.water_selected if 0 <= i < len(self.water_layers)
        }
        if normals is not None:
            self.water_normals = list(normals or ())
        self.water_started_at = time.monotonic()
        self.water_dirty = True
        if self.initialized:
            self._upload_lines()

    def set_water_selection(self, indices):
        self.water_selected = {
            int(index) for index in (indices or ())
            if 0 <= int(index) < len(self.water_layers)
        }
        if self.initialized:
            self._upload_lines()

    def set_water_transform_mode(self, mode):
        if mode not in (None, "move", "rotate", "scale"):
            raise ValueError("Modo de transformación de Agua/Lava desconocido.")
        self.water_transform_active = mode is not None
        self.transform_mode = mode
        if self.initialized:
            self._upload_lines()

    def water_hit_test(self, x, y):
        """Devuelve la capa MDL3 más cercana bajo un toque en el visor."""
        if self.scene is None or not self.water_layers:
            return -1
        mvp = self.camera.view_projection(
            self.width, self.height, self.scene.radius
        ).T
        try:
            inverse = np.linalg.inv(mvp)
        except np.linalg.LinAlgError:
            return -1
        nx = 2.0 * float(x) / max(self.width, 1) - 1.0
        ny = 1.0 - 2.0 * float(y) / max(self.height, 1)
        near = inverse @ np.array([nx, ny, -1.0, 1.0], dtype=np.float64)
        far = inverse @ np.array([nx, ny, 1.0, 1.0], dtype=np.float64)
        if abs(float(near[3])) < 1e-9 or abs(float(far[3])) < 1e-9:
            return -1
        origin = near[:3] / near[3]
        direction = far[:3] / far[3] - origin
        direction /= max(float(np.linalg.norm(direction)), 1e-12)
        best_distance = float("inf")
        best_layer = -1
        for layer_index, layer in enumerate(self.water_layers):
            vertices = np.asarray(layer.get("datos", ()), dtype=np.float64)
            if vertices.size < 9:
                continue
            triangles = vertices.reshape(-1, 3, 9)[:, :, :3]
            v0, v1, v2 = triangles[:, 0], triangles[:, 1], triangles[:, 2]
            edge1, edge2 = v1 - v0, v2 - v0
            h = np.cross(np.broadcast_to(direction, edge2.shape), edge2)
            determinant = np.einsum("ij,ij->i", edge1, h)
            valid = np.abs(determinant) > 1e-9
            inv_det = np.zeros_like(determinant)
            inv_det[valid] = 1.0 / determinant[valid]
            offset = origin - v0
            u = np.einsum("ij,ij->i", offset, h) * inv_det
            q = np.cross(offset, edge1)
            v = np.einsum("j,ij->i", direction, q) * inv_det
            distance = np.einsum("ij,ij->i", edge2, q) * inv_det
            hit = valid & (u >= 0.0) & (v >= 0.0) & (u + v <= 1.0) & (distance >= 0.0)
            if np.any(hit):
                candidate = float(distance[hit].min())
                if candidate < best_distance:
                    best_distance = candidate
                    best_layer = layer_index
        return best_layer

    def set_water_tints(self, surface=None, relief=None):
        """Aplica los tintes MAPD de superficie y relieve del editor de PC."""
        if surface is not None:
            values = tuple(max(0.0, min(1.0, float(v))) for v in surface[:3])
            if len(values) == 3:
                self.water_tints["superficie"] = values
        if relief is not None:
            values = tuple(max(0.0, min(1.0, float(v))) for v in relief[:3])
            if len(values) == 3:
                self.water_tints["relieve"] = values

    def _delete_water_buffers(self):
        gl = self.gl
        if self.water_vbo:
            gl.glDeleteBuffers(1, [self.water_vbo])
            gl.glDeleteVertexArrays(1, [self.water_vao])
        if self.water_textures:
            gl.glDeleteTextures(len(self.water_textures), self.water_textures)
        if self.water_normal_textures:
            gl.glDeleteTextures(len(self.water_normal_textures),
                                self.water_normal_textures)
        self.water_vao = self.water_vbo = 0
        self.water_textures = []
        self.water_normal_textures = []
        self.water_runs = []

    def _upload_water(self):
        gl = self.gl
        self._delete_water_buffers()
        arrays = []
        start = 0
        for layer in self.water_layers:
            data = np.asarray(layer.get("datos", ()), dtype=np.float32).reshape(-1, 9)
            count = len(data)
            self.water_runs.append((start, count))
            start += count
            if count:
                arrays.append(data)
            self.water_textures.append(self._upload_texture(layer.get("img")))
        if self.water_layers and any(layer.get("relieve") for layer in self.water_layers):
            self.water_normal_textures = [
                self._upload_texture(image) for image in self.water_normals
            ]
        if arrays:
            vertices = np.ascontiguousarray(np.concatenate(arrays), dtype=np.float32)
            self.water_vao = gl.glGenVertexArrays(1)
            gl.glBindVertexArray(self.water_vao)
            self.water_vbo = gl.glGenBuffers(1)
            gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.water_vbo)
            gl.glBufferData(gl.GL_ARRAY_BUFFER, vertices.nbytes, vertices,
                            gl.GL_STATIC_DRAW)
            stride = 9 * 4
            for location, size, offset in ((0, 3, 0), (1, 2, 12), (2, 4, 20)):
                gl.glEnableVertexAttribArray(location)
                gl.glVertexAttribPointer(location, size, gl.GL_FLOAT, gl.GL_FALSE,
                                         stride, ctypes.c_void_p(offset))
            gl.glBindVertexArray(0)
        self.water_dirty = False

    def _draw_water(self, mvp):
        if self.water_dirty:
            self._upload_water()
        if not self.water_vao or not self.water_layers:
            return
        gl = self.gl
        elapsed = max(0.0, time.monotonic() - self.water_started_at)
        gl.glUseProgram(self.program)
        gl.glUniformMatrix4fv(self.uniforms["uMVP"], 1, gl.GL_FALSE, mvp)
        gl.glUniform1i(self.uniforms["uTex"], 0)
        gl.glUniform1i(self.uniforms["uUseTex"], 1)
        gl.glUniform1i(self.uniforms["uUseCol"], 1)
        gl.glUniform1i(self.uniforms["uUseAlpha"], 1)
        gl.glUniform1i(self.uniforms["uUseFade"], 0)
        gl.glUniform1f(self.uniforms["uGanancia"],
                       float(getattr(self.scene, "ganancia", 1.0)))
        gl.glUniform3f(self.uniforms["uEye"], *self.camera.eye().tolist())
        gl.glUniform2f(self.uniforms["uFade"], 0.0, 1.0)
        gl.glUniform3f(self.uniforms["uOffset"], 0.0, 0.0, 0.0)
        gl.glActiveTexture(gl.GL_TEXTURE0)
        gl.glBindVertexArray(self.water_vao)
        gl.glEnable(gl.GL_BLEND)
        gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
        gl.glDepthMask(gl.GL_FALSE)
        gl.glDisable(gl.GL_CULL_FACE)
        normal_texture = 0
        if self.water_normal_textures:
            normal_index = int(elapsed * 20.0) % len(self.water_normal_textures)
            normal_texture = self.water_normal_textures[normal_index]
        for layer_index, (layer, texture, (start, count)) in enumerate(zip(
                self.water_layers, self.water_textures, self.water_runs)):
            if count <= 0:
                continue
            velocity = layer.get("vel", (0.0, 0.0))
            gl.glUniform2f(self.uniforms["uUV"],
                           float(velocity[0]) * 60.0 * elapsed,
                           float(velocity[1]) * 60.0 * elapsed)
            gl.glUniform1i(self.uniforms["uUseTex"], int(bool(texture)))
            if layer_index in self.water_selected:
                gl.glUniform4f(self.uniforms["uTint"], 1.0, 0.78, 0.24, 1.0)
            else:
                gl.glUniform4f(self.uniforms["uTint"],
                               *self.water_tints["superficie"], 1.0)
            gl.glBindTexture(gl.GL_TEXTURE_2D, texture or self.white_texture)
            gl.glDrawArrays(gl.GL_TRIANGLES, start, count)
            if layer.get("relieve") and normal_texture:
                gl.glUniform2f(self.uniforms["uUV"], 0.0, 0.0)
                gl.glUniform1i(self.uniforms["uUseCol"], 0)
                gl.glUniform4f(self.uniforms["uTint"],
                               *self.water_tints["relieve"], 1.0)
                gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE)
                gl.glBindTexture(gl.GL_TEXTURE_2D, normal_texture)
                gl.glDrawArrays(gl.GL_TRIANGLES, start, count)
                gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
                gl.glUniform1i(self.uniforms["uUseCol"], 1)
                gl.glUniform4f(self.uniforms["uTint"], 1.0, 1.0, 1.0, 1.0)
        gl.glUniform2f(self.uniforms["uUV"], 0.0, 0.0)
        gl.glUniform1i(self.uniforms["uUseTex"], int(self.show_textures))
        gl.glUniform1i(self.uniforms["uUseCol"], int(self.show_vertex_colors))
        gl.glBindVertexArray(0)
        gl.glDepthMask(gl.GL_TRUE)
        gl.glDisable(gl.GL_BLEND)
        if self.backface_cull:
            gl.glEnable(gl.GL_CULL_FACE)

    def _upload_scene(self):
        gl = self.gl
        self._delete_scene_buffers()
        if self.scene is None or self.scene.vertices is None:
            return
        vertices = np.ascontiguousarray(self.scene.vertices, dtype=np.float32)
        indices = np.ascontiguousarray(self.scene.indices, dtype=np.uint32)
        self.vao = gl.glGenVertexArrays(1)
        gl.glBindVertexArray(self.vao)
        self.vbo = gl.glGenBuffers(1)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.vbo)
        gl.glBufferData(gl.GL_ARRAY_BUFFER, vertices.nbytes, vertices,
                        gl.GL_STATIC_DRAW)
        stride = 9 * 4
        for location, size, offset in ((0, 3, 0), (1, 2, 12), (2, 4, 20)):
            gl.glEnableVertexAttribArray(location)
            gl.glVertexAttribPointer(location, size, gl.GL_FLOAT, gl.GL_FALSE,
                                     stride, ctypes.c_void_p(offset))
        self.ibo = gl.glGenBuffers(1)
        gl.glBindBuffer(gl.GL_ELEMENT_ARRAY_BUFFER, self.ibo)
        gl.glBufferData(gl.GL_ELEMENT_ARRAY_BUFFER, indices.nbytes, indices,
                        gl.GL_STATIC_DRAW)
        gl.glBindVertexArray(0)
        self.textures = [self._upload_texture(image)
                         for image in self.scene.images]
        self._upload_lines()
    
    def _upload_lines(self):
        gl = self.gl
        lines = []
        # The toolbar can toggle overlays before a map has been loaded.
        # In that state there is no scene from which to obtain line geometry.
        if self.scene is not None:
            if self.show_grid and self.scene.grid_lines is not None:
                lines.append(np.asarray(self.scene.grid_lines, dtype=np.float32))
            if self.show_collision and self.scene.coll_lines is not None:
                lines.append(np.asarray(self.scene.coll_lines, dtype=np.float32))
            if self.show_collision and self.scene.limit_lines is not None:
                lines.append(np.asarray(self.scene.limit_lines, dtype=np.float32))
            self._collision_brush_line_index = None
            if self.collision_brush_lines is not None:
                self._collision_brush_line_index = len(lines)
                lines.append(np.asarray(self.collision_brush_lines, dtype=np.float32))
            if self.selected_collision_brush_lines is not None:
                self._collision_brush_selection_index = len(lines)
                lines.append(np.asarray(
                    self.selected_collision_brush_lines, dtype=np.float32
                ))
            else:
                self._collision_brush_selection_index = None
            self._vertex_edit_line_index = None
            self._vertex_edge_line_index = None
            self._selected_vertex_edit_line_index = None
            if self.unselected_vertex_edit_lines is not None and len(self.unselected_vertex_edit_lines):
                self._vertex_edit_line_index = len(lines)
                lines.append(np.asarray(self.unselected_vertex_edit_lines, dtype=np.float32))
            if self.vertex_edit_lines is not None and len(self.vertex_edit_lines):
                self._vertex_edge_line_index = len(lines)
                lines.append(np.asarray(self.vertex_edit_lines, dtype=np.float32))
            if self.selected_vertex_edit_lines is not None and len(self.selected_vertex_edit_lines):
                self._selected_vertex_edit_line_index = len(lines)
                lines.append(np.asarray(self.selected_vertex_edit_lines, dtype=np.float32))
        if self.line_vbo:
            gl.glDeleteBuffers(1, [self.line_vbo])
            gl.glDeleteVertexArrays(1, [self.line_vao])
            self.line_vao = self.line_vbo = 0
        self._line_ranges = []
        selection_keys = set(getattr(self, "selected_part_keys", set()))
        if not selection_keys and self.selected_part_key is not None:
            selection_keys.add(self.selected_part_key)
        self._selection_line_indices = set()
        if self.scene is not None:
            vertices = np.asarray(self.scene.vertices, dtype=np.float32)[:, :3]
            for draw in self.scene.draws:
                part = getattr(draw, "part", None)
                if part is None:
                    continue
                key = (getattr(part, "group", None), getattr(part, "index", None))
                if key not in selection_keys or key in self.hidden_parts or not getattr(draw, "count", 0):
                    continue
                indices = np.asarray(self.scene.indices[
                    draw.start:draw.start + draw.count
                ], dtype=np.int64).reshape(-1, 3)
                edges = np.concatenate((indices[:, [0, 1]], indices[:, [1, 2]],
                                        indices[:, [2, 0]]), axis=0).reshape(-1)
                if len(edges) and int(edges.max()) < len(vertices):
                    self._selection_line_indices.add(len(lines))
                    lines.append(np.ascontiguousarray(vertices[edges], dtype=np.float32))
        self._gizmo_axis_segments = {}
        self._gizmo_line_indices = {}
        if self.transform_mode and self.scene is not None and (
                self.water_transform_active and self.water_selected or selection_keys):
            if self.water_transform_active and self.water_selected:
                selected_water = [
                    np.asarray(self.water_layers[i].get("datos", ()), dtype=np.float32)
                    .reshape(-1, 9)[:, :3]
                    for i in sorted(self.water_selected)
                    if 0 <= i < len(self.water_layers)
                ]
                selected_water = [points for points in selected_water if len(points)]
                if selected_water:
                    points = np.concatenate(selected_water, axis=0)
                    low, high = points.min(axis=0), points.max(axis=0)
                    center = (low + high) * 0.5
                    object_size = float(np.max(high - low))
                else:
                    center = None
                    object_size = 0.0
            else:
                selected_draws = [
                    draw for draw in self.scene.draws
                    if (getattr(getattr(draw, "part", None), "group", None),
                        getattr(getattr(draw, "part", None), "index", None)) in selection_keys
                ]
                if selected_draws:
                    center = np.mean(
                        [np.asarray(draw.center, dtype=np.float32) for draw in selected_draws],
                        axis=0,
                    )
                    vertices = np.asarray(self.scene.vertices, dtype=np.float32)[:, :3]
                    object_sizes = []
                    for draw in selected_draws:
                        start, end = int(draw.start), int(draw.start + draw.count)
                        indices = np.asarray(self.scene.indices[start:end], dtype=np.int64)
                        if len(indices) and int(indices.max()) < len(vertices):
                            points = vertices[indices.reshape(-1)]
                            if len(points):
                                object_sizes.append(float(np.max(np.ptp(points, axis=0))))
                    object_size = max(object_sizes, default=0.0)
                else:
                    center = None
                    object_size = 0.0
            if center is not None:
                self._gizmo_center = np.asarray(center, dtype=np.float32)
                axis_length = max(object_size * 0.72, float(self.scene.radius) * 0.012, 0.12)
                axis_vectors = (
                    np.array([1.0, 0.0, 0.0], dtype=np.float32),
                    np.array([0.0, 1.0, 0.0], dtype=np.float32),
                    np.array([0.0, 0.0, 1.0], dtype=np.float32),
                )
                for axis_index, axis in enumerate(axis_vectors):
                    end = self._gizmo_center + axis * axis_length
                    side = np.cross(axis, np.array([0.0, 0.0, 1.0], dtype=np.float32))
                    if float(np.linalg.norm(side)) < 1e-5:
                        side = np.cross(axis, np.array([0.0, 1.0, 0.0], dtype=np.float32))
                    side /= max(float(np.linalg.norm(side)), 1e-6)
                    head = axis_length * 0.10
                    arrow = np.asarray([
                        self._gizmo_center, end,
                        end, end - axis * head + side * head * 0.45,
                        end, end - axis * head - side * head * 0.45,
                    ], dtype=np.float32)
                    self._gizmo_axis_segments[axis_index] = (self._gizmo_center.copy(), end.copy())
                    self._gizmo_line_indices[axis_index] = len(lines)
                    lines.append(arrow)
            else:
                self._gizmo_center = None
        else:
            self._gizmo_center = None
        self._lighting_gizmo_axis_segments = {}
                draw for draw in self.scene.draws
                if (getattr(getattr(draw, "part", None), "group", None),
                    getattr(getattr(draw, "part", None), "index", None)) in selection_keys
            ]
            if selected_draws:
                center = np.mean(
                    [np.asarray(draw.center, dtype=np.float32) for draw in selected_draws],
                    axis=0,
                )
                self._gizmo_center = center
                # Scale the gizmo to the selected geometry, not the whole map.
                vertices = np.asarray(self.scene.vertices, dtype=np.float32)[:, :3]
                object_sizes = []
                for draw in selected_draws:
                    start, end = int(draw.start), int(draw.start + draw.count)
                    indices = np.asarray(self.scene.indices[start:end], dtype=np.int64)
                    if len(indices) and int(indices.max()) < len(vertices):
                        points = vertices[indices.reshape(-1)]
                        if len(points):
                            object_sizes.append(float(np.max(np.ptp(points, axis=0))))
                object_size = max(object_sizes, default=0.0)
                axis_length = max(object_size * 0.72, float(self.scene.radius) * 0.012, 0.12)
                axis_vectors = (
                    np.array([1.0, 0.0, 0.0], dtype=np.float32),
                    np.array([0.0, 1.0, 0.0], dtype=np.float32),
                    np.array([0.0, 0.0, 1.0], dtype=np.float32),
                )
                for axis_index, axis in enumerate(axis_vectors):
                    end = center + axis * axis_length
                    side = np.cross(axis, np.array([0.0, 0.0, 1.0], dtype=np.float32))
                    if float(np.linalg.norm(side)) < 1e-5:
                        side = np.cross(axis, np.array([0.0, 1.0, 0.0], dtype=np.float32))
                    side /= max(float(np.linalg.norm(side)), 1e-6)
                    head = axis_length * 0.10
                    arrow = np.asarray([
                        center, end,
                        end, end - axis * head + side * head * 0.45,
                        end, end - axis * head - side * head * 0.45,
                    ], dtype=np.float32)
                    self._gizmo_axis_segments[axis_index] = (center.copy(), end.copy())
                    self._gizmo_line_indices[axis_index] = len(lines)
                    lines.append(arrow)
            else:
                self._gizmo_center = None
        else:
            self._gizmo_center = None
        self._lighting_gizmo_axis_segments = {}
        self._lighting_gizmo_line_indices = {}
        if self.lighting_gizmo_center is not None and self.scene is not None:
            center = np.asarray(self.lighting_gizmo_center, dtype=np.float32)
            axis_length = max(float(self.scene.radius) * 0.18, 0.5)
            axis_vectors = (
                np.array([1.0, 0.0, 0.0], dtype=np.float32),
                np.array([0.0, 1.0, 0.0], dtype=np.float32),
                np.array([0.0, 0.0, 1.0], dtype=np.float32),
            )
            for axis_index, axis in enumerate(axis_vectors):
                end = center + axis * axis_length
                side = np.cross(axis, np.array([0.0, 0.0, 1.0], dtype=np.float32))
                if float(np.linalg.norm(side)) < 1e-5:
                    side = np.cross(axis, np.array([0.0, 1.0, 0.0], dtype=np.float32))
                side /= max(float(np.linalg.norm(side)), 1e-6)
                head = axis_length * 0.12
                arrow = np.asarray([
                    center, end,
                    end, end - axis * head + side * head * 0.5,
                    end, end - axis * head - side * head * 0.5,
                ], dtype=np.float32)
                self._lighting_gizmo_axis_segments[axis_index] = (center.copy(), end.copy())
                self._lighting_gizmo_line_indices[axis_index] = len(lines)
                lines.append(arrow)
        if not lines:
            return
        combined = np.ascontiguousarray(np.concatenate(lines), dtype=np.float32)
        start = 0
        for array in lines:
            self._line_ranges.append((start, len(array)))
            start += len(array)
        self.line_vao = gl.glGenVertexArrays(1)
        gl.glBindVertexArray(self.line_vao)
        self.line_vbo = gl.glGenBuffers(1)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.line_vbo)
        gl.glBufferData(gl.GL_ARRAY_BUFFER, combined.nbytes, combined,
                        gl.GL_STATIC_DRAW)
        gl.glEnableVertexAttribArray(0)
        gl.glVertexAttribPointer(0, 3, gl.GL_FLOAT, gl.GL_FALSE, 12,
                                 ctypes.c_void_p(0))
        gl.glBindVertexArray(0)

    def _delete_scene_buffers(self):
        gl = self.gl
        if self.vbo:
            gl.glDeleteBuffers(1, [self.vbo])
            gl.glDeleteBuffers(1, [self.ibo])
            gl.glDeleteVertexArrays(1, [self.vao])
        if self.line_vbo:
            gl.glDeleteBuffers(1, [self.line_vbo])
            gl.glDeleteVertexArrays(1, [self.line_vao])
        if self.textures:
            gl.glDeleteTextures(len(self.textures), self.textures)
        self.vao = self.vbo = self.ibo = 0
        self.line_vao = self.line_vbo = 0
        self.textures = []

    def render(self):
        if not self.initialized:
            self.initialize()
        gl = self.gl
        gl.glViewport(0, 0, self.width, self.height)
        gl.glClear(gl.GL_COLOR_BUFFER_BIT | gl.GL_DEPTH_BUFFER_BIT)
        if self.scene is None:
            return
        if not self.vao:
            self._upload_scene()
        if not self.vao:
            return
        scene = self.scene
        mvp = self.camera.view_projection(self.width, self.height, scene.radius)
        gl.glEnable(gl.GL_DEPTH_TEST)
        gl.glDepthMask(gl.GL_TRUE)
        if self.backface_cull:
            gl.glEnable(gl.GL_CULL_FACE)
        else:
            gl.glDisable(gl.GL_CULL_FACE)
        gl.glUseProgram(self.program)
        gl.glUniformMatrix4fv(self.uniforms["uMVP"], 1, gl.GL_FALSE, mvp)
        gl.glUniform1i(self.uniforms["uTex"], 0)
        gl.glUniform1i(self.uniforms["uUseTex"], int(self.show_textures))
        gl.glUniform1i(self.uniforms["uUseCol"], int(self.show_vertex_colors))
        gl.glUniform1i(self.uniforms["uUseAlpha"], 1)
        gl.glUniform1f(self.uniforms["uGanancia"],
                       float(getattr(scene, "ganancia", 1.0)))
        gl.glUniform1i(self.uniforms["uUseFade"], 0)
        gl.glUniform3f(self.uniforms["uEye"], *self.camera.eye().tolist())
        gl.glUniform2f(self.uniforms["uFade"], 0.0, 1.0)
        gl.glUniform3f(self.uniforms["uOffset"], 0.0, 0.0, 0.0)
        gl.glUniform2f(self.uniforms["uUV"], 0.0, 0.0)
        gl.glUniform4f(self.uniforms["uTint"], 1.0, 1.0, 1.0, 1.0)
        gl.glActiveTexture(gl.GL_TEXTURE0)
        gl.glBindVertexArray(self.vao)

        visible_draws = [draw for draw in scene.draws
                         if (getattr(getattr(draw, "part", None), "group", None),
                             getattr(getattr(draw, "part", None), "index", None))
                         not in self.hidden_parts]
        opaque = [draw for draw in visible_draws if not self._draw_uses_alpha(draw)]
        transparent = [draw for draw in visible_draws if self._draw_uses_alpha(draw)]
        eye = self.camera.eye()
        transparent.sort(
            key=lambda draw: -float(np.linalg.norm(
                np.asarray(draw.center, dtype=np.float32) - eye
            ))
        )
        for draw in opaque:
            self._draw_part(draw)
        if transparent:
            gl.glEnable(gl.GL_BLEND)
            gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
            gl.glDepthMask(gl.GL_FALSE)
            for draw in transparent:
                self._draw_part(draw)
            gl.glDepthMask(gl.GL_TRUE)
            gl.glDisable(gl.GL_BLEND)
        gl.glBindVertexArray(0)
        self._draw_water(mvp)
        if self.line_vao:
            gl.glUseProgram(self.line_program)
            gl.glUniformMatrix4fv(self.line_uniforms["uMVP"], 1,
                                  gl.GL_FALSE, mvp)
            gl.glBindVertexArray(self.line_vao)
            colors = ((0.32, 0.36, 0.42, 0.65),
                      (0.2, 0.75, 1.0, 0.9),
                      (1.0, 0.72, 0.2, 0.9),
                      (1.0, 0.85, 0.15, 1.0))
            for line_index, (start, count) in enumerate(self._line_ranges):
                is_selection = line_index in self._selection_line_indices
                gizmo_axis = next((axis for axis, index in self._gizmo_line_indices.items()
                                   if index == line_index), None)
                lighting_axis = next((axis for axis, index in self._lighting_gizmo_line_indices.items()
                                       if index == line_index), None)
                gizmo_colors = {
                    0: (1.0, 0.12, 0.12, 1.0),
                    1: (0.12, 1.0, 0.22, 1.0),
                    2: (0.18, 0.42, 1.0, 1.0),
                }
                collision_selected = (
                    line_index == getattr(self, "_collision_brush_selection_index", None)
                )
                collision_brush_start = (
                    line_index == getattr(self, "_collision_brush_line_index", None)
                )
                vertex_edit = line_index == getattr(self, "_vertex_edit_line_index", None)
                selected_vertex_edit = line_index == getattr(self, "_selected_vertex_edit_line_index", None)
                vertex_edges = line_index == getattr(self, "_vertex_edge_line_index", None)
                color = ((1.0, 0.82, 0.12, 1.0) if selected_vertex_edit
                         else (0.42, 0.52, 0.68, 0.55) if vertex_edges
                         else (0.72, 0.78, 0.88, 0.82) if vertex_edit
                         else (1.0, 0.85, 0.15, 1.0) if is_selection or collision_selected
                         else (0.25, 0.9, 0.75, 0.95) if collision_brush_start
                         else gizmo_colors[gizmo_axis] if gizmo_axis is not None
                         else gizmo_colors[lighting_axis] if lighting_axis is not None
                         else colors[line_index % 3])
                gl.glUniform4f(self.line_uniforms["uColor"], *color)
                if gizmo_axis is not None:
                    gl.glLineWidth(3.0)
                else:
                    gl.glLineWidth(1.0)
                gl.glDrawArrays(gl.GL_LINES, start, count)
            gl.glLineWidth(1.0)
            gl.glBindVertexArray(0)


    def _project_gizmo_point(self, point):
        if self.scene is None:
            return None
        mvp = self.camera.view_projection(self.width, self.height, self.scene.radius)
        clip = mvp.T @ np.array([float(point[0]), float(point[1]),
                                float(point[2]), 1.0], dtype=np.float32)
        if abs(float(clip[3])) < 1e-8:
            return None
        ndc = clip[:3] / clip[3]
        if ndc[2] < -1.0 or ndc[2] > 1.0:
            return None
        return np.array([
            (float(ndc[0]) + 1.0) * self.width * 0.5,
            (1.0 - float(ndc[1])) * self.height * 0.5,
        ], dtype=np.float32)

    def gizmo_hit_test(self, x, y, tolerance=30.0):
        if not self.transform_mode or self._gizmo_center is None:
            return None
        point = np.array([float(x), float(y)], dtype=np.float32)
        best = (float(tolerance), None)
        for axis_index, (start_world, end_world) in self._gizmo_axis_segments.items():
            start = self._project_gizmo_point(start_world)
            end = self._project_gizmo_point(end_world)
            if start is None or end is None:
                continue
            segment = end - start
            length2 = float(np.dot(segment, segment))
            if length2 < 1.0:
                continue
            t = max(0.0, min(1.0, float(np.dot(point - start, segment) / length2)))
            distance = float(np.linalg.norm(point - (start + segment * t)))
            if distance < best[0]:
                best = (distance, axis_index)
        return best[1]

    def gizmo_drag_values(self, axis_index, start_xy, end_xy):
        if axis_index not in self._gizmo_axis_segments:
            raise ValueError("No se encontró el eje del control.")
        start_world, end_world = self._gizmo_axis_segments[axis_index]
        start_screen = self._project_gizmo_point(start_world)
        end_screen = self._project_gizmo_point(end_world)
        center_screen = self._project_gizmo_point(self._gizmo_center)
        if start_screen is None or end_screen is None or center_screen is None:
            raise ValueError("No se pudo proyectar el control en pantalla.")
        axis_screen = end_screen - start_screen
        pixel_length = max(float(np.linalg.norm(axis_screen)), 1.0)
        direction = axis_screen / pixel_length
        drag = np.asarray(end_xy, dtype=np.float32) - np.asarray(start_xy, dtype=np.float32)
        along = float(np.dot(drag, direction))
        world_length = float(np.linalg.norm(end_world - start_world))
        mode = self.transform_mode
        values = [0.0, 0.0, 0.0]
        if mode == "move":
            values[axis_index] = along * world_length / pixel_length
        elif mode == "scale":
            values[axis_index] = max(0.001, min(100.0, math.exp(along / pixel_length)))
        elif mode == "rotate":
            start_vec = np.asarray(start_xy, dtype=np.float32) - center_screen
            end_vec = np.asarray(end_xy, dtype=np.float32) - center_screen
            a0 = math.atan2(float(start_vec[1]), float(start_vec[0]))
            a1 = math.atan2(float(end_vec[1]), float(end_vec[0]))
            delta = (a1 - a0 + math.pi) % (2.0 * math.pi) - math.pi
            values[axis_index] = math.degrees(delta)
        else:
            raise ValueError("Selecciona Mover, Girar o Tamaño.")
        if mode == "scale":
            values = [1.0, 1.0, 1.0]
            values[axis_index] = max(0.001, min(100.0, math.exp(along / pixel_length)))
        return tuple(values)

    def set_lighting_gizmo(self, point):
        self.lighting_gizmo_center = (
            None if point is None else np.asarray(point, dtype=np.float32).copy()
        )
        if self.initialized:
            self._upload_lines()

    def lighting_gizmo_hit_test(self, x, y, tolerance=34.0):
        if self.lighting_gizmo_center is None:
            return -1
        point = np.array([float(x), float(y)], dtype=np.float32)
        best = (float(tolerance), -1)
        for axis_index, (start_world, end_world) in self._lighting_gizmo_axis_segments.items():
            start = self._project_gizmo_point(start_world)
            end = self._project_gizmo_point(end_world)
            if start is None or end is None:
                continue
            segment = end - start
            length2 = float(np.dot(segment, segment))
            if length2 < 1.0:
                continue
            t = max(0.0, min(1.0, float(np.dot(point - start, segment) / length2)))
            distance = float(np.linalg.norm(point - (start + segment * t)))
            if distance < best[0]:
                best = (distance, axis_index)
        return best[1]

    def lighting_gizmo_drag_values(self, axis_index, start_xy, end_xy):
        if axis_index not in self._lighting_gizmo_axis_segments:
            raise ValueError("No se encontró el eje del gizmo de iluminación.")
        start_world, end_world = self._lighting_gizmo_axis_segments[axis_index]
        start_screen = self._project_gizmo_point(start_world)
        end_screen = self._project_gizmo_point(end_world)
        if start_screen is None or end_screen is None:
            raise ValueError("No se pudo proyectar el gizmo de iluminación.")
        axis_screen = end_screen - start_screen
        pixel_length = max(float(np.linalg.norm(axis_screen)), 1.0)
        direction = axis_screen / pixel_length
        drag = np.asarray(end_xy, dtype=np.float32) - np.asarray(start_xy, dtype=np.float32)
        along = float(np.dot(drag, direction))
        world_length = float(np.linalg.norm(end_world - start_world))
        values = [0.0, 0.0, 0.0]
        values[int(axis_index)] = along * world_length / pixel_length
        return tuple(values)

    def _draw_part(self, draw):
        gl = self.gl
        texture_index = self._animated_texture_index(draw)
        has_texture = (0 <= texture_index < len(self.textures)
                       and self.textures[texture_index] != 0)
        texture = self.textures[texture_index] if has_texture else self.white_texture
        gl.glUniform1i(self.uniforms["uUseTex"], int(self.show_textures and has_texture))
        gl.glBindTexture(gl.GL_TEXTURE_2D, texture)
        gl.glDrawElements(gl.GL_TRIANGLES, int(draw.count),
                          gl.GL_UNSIGNED_INT,
                          ctypes.c_void_p(int(draw.start) * 4))

    def orbit_touch(self, dx, dy):
        self.camera.orbit(dx, dy)

    def pan_touch(self, dx, dy):
        self.camera.pan(dx, dy, self.height)

    def pinch_zoom(self, scale_delta):
        self.camera.zoom(scale_delta)

    def set_vertex_edit_overlay(self, edges, selected_points, unselected_points=None):
        """Muestra los vértices y aristas del EditorVertices original sobre el mapa."""
        self.vertex_edit_lines = None
        self.selected_vertex_edit_lines = None
        self.unselected_vertex_edit_lines = None
        if self.scene is not None:
            radius = max(float(self.scene.radius) * 0.006, 0.08)
            def crosses(points, scale):
                if points is None or not len(points):
                    return None
                out = []
                for point in np.asarray(points, dtype=np.float32).reshape(-1, 3):
                    for axis in np.eye(3, dtype=np.float32):
                        delta = axis * radius * scale
                        out.extend((point - delta, point + delta))
                return np.asarray(out, dtype=np.float32)
            self.vertex_edit_lines = np.asarray(edges, dtype=np.float32) if edges is not None and len(edges) else None
            self.unselected_vertex_edit_lines = crosses(unselected_points, 0.55)
            self.selected_vertex_edit_lines = crosses(selected_points, 1.15)
        if self.initialized and self.scene is not None:
            self._upload_lines()

    def refresh_vertices(self):
        """Sube al VBO la geometría temporal modificada por EditorVertices."""
        if not self.initialized or not self.vbo or self.scene is None:
            return
        vertices = np.ascontiguousarray(self.scene.vertices, dtype=np.float32)
        gl = self.gl
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.vbo)
        gl.glBufferData(gl.GL_ARRAY_BUFFER, vertices.nbytes, vertices, gl.GL_STATIC_DRAW)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, 0)

    def refresh_colors(self):
        """Actualiza solo el VBO de vértices tras una pasada de pintura."""
        if not self.initialized or not self.vbo or self.scene is None:
            return
        vertices = np.ascontiguousarray(self.scene.vertices, dtype=np.float32)
        gl = self.gl
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.vbo)
        gl.glBufferData(gl.GL_ARRAY_BUFFER, vertices.nbytes, vertices,
                        gl.GL_STATIC_DRAW)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, 0)

    def release(self):
        """Release GPU resources; call with this renderer's EGL context current."""
        if not self.initialized:
            return
        self._delete_scene_buffers()
        self._delete_water_buffers()
        self.gl.glDeleteProgram(self.program)
        self.gl.glDeleteProgram(self.line_program)
        if self.white_texture:
            self.gl.glDeleteTextures(1, [self.white_texture])
            self.white_texture = 0
        self.program = self.line_program = 0
        self.initialized = False
