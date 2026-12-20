"""Python entry points called by the native Android activity and GLES thread."""
from __future__ import annotations

from pathlib import Path

_renderer = None
_last_path = None


def configure(data_directory: str, resource_directory: str) -> None:
    from app.core import platform_paths
    Path(data_directory).mkdir(parents=True, exist_ok=True)
    platform_paths.configure_data_dir(data_directory)
    platform_paths.configure_resource_dir(resource_directory)


def surface_created() -> str:
    global _renderer
    from app.android_gles_api import AndroidGLES3
    from app.viewer3d.android_renderer import GLES3Renderer
    _renderer = GLES3Renderer(AndroidGLES3())
    _renderer.initialize()
    if _last_path:
        return open_map(_last_path)
    return "Renderer OpenGL ES 3.0 listo · abre un mapa BT3 o TTT"


def surface_changed(width: int, height: int) -> None:
    if _renderer is not None:
        _renderer.resize(width, height)


def draw_frame() -> None:
    if _renderer is not None:
        _renderer.render()


def open_map(path: str) -> str:
    global _last_path
    if _renderer is None:
        raise RuntimeError("El visor todavía no está preparado.")
    from app.core import formato
    from app.viewer3d import scene
    fmt, container, entry, model = formato.abrir(path, load_vertices=True)
    built_scene = scene.build(model)
    if not built_scene.draws:
        raise ValueError("El archivo se reconoce, pero no contiene geometría visible.")
    _renderer.set_scene(built_scene)
    _last_path = path
    return (f"{fmt} · {len(model.parts)} partes · "
            f"{len(model.textures)} texturas · {len(built_scene.indices) // 3} triángulos")


def orbit_touch(dx: float, dy: float) -> None:
    if _renderer is not None:
        _renderer.orbit_touch(dx, dy)


def pan_touch(dx: float, dy: float) -> None:
    if _renderer is not None:
        _renderer.pan_touch(dx, dy)


def pinch_zoom(delta: float) -> None:
    if _renderer is not None:
        _renderer.pinch_zoom(delta)


def reset_camera() -> None:
    if _renderer is not None and _renderer.scene is not None:
        _renderer.camera.target = _renderer.scene.center
        _renderer.camera.distance = max(_renderer.scene.radius * 2.8, 1.0)


def toggle_grid() -> bool:
    if _renderer is None:
        return False
    _renderer.show_grid = not _renderer.show_grid
    _renderer._upload_lines()
    return _renderer.show_grid


def toggle_collision() -> bool:
    if _renderer is None:
        return False
    _renderer.show_collision = not _renderer.show_collision
    _renderer._upload_lines()
    return _renderer.show_collision
