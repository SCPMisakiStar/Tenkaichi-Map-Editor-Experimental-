"""Editor Android: bridge de edición y exportación BT3/TTT."""
from __future__ import annotations

from pathlib import Path

_renderer = None
_last_path = None
_container = None
_entry_index = None
_model = None
_format = None
_selected_part = 0
_selected_parts: set[int] = set()
_diag_path = None
_diag_last_gl_error = {}
_diag_frame_count = 0
_diag_last_health = 0.0
_diag_last_health_frames = 0
_diag_last_lighting_error = (None, 0.0)
_diag_last_render_error = (None, 0.0)
_diag_last_slow_frame = 0.0
_diag_surface_generation = 0


def _diag(level: str, category: str, message: str, exc_info: bool = False) -> None:
    """Escribe telemetría ligera fuera del registro exclusivo de crashes."""
    if _diag_path is None:
        return
    try:
        import traceback
        from datetime import datetime
        path = Path(_diag_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().astimezone().isoformat(timespec="milliseconds")
        details = "\n" + traceback.format_exc() if exc_info else ""
        line = f"[{stamp}] [{level.upper()}] [{category}] {message}{details}\n"
        with path.open("a", encoding="utf-8") as stream:
            stream.write(line)
        if path.stat().st_size > 1_500_000:
            path.write_bytes(path.read_bytes()[-1_000_000:])
    except Exception:
        pass


def configure(data_directory: str, resource_directory: str,
              diagnostic_directory: str | None = None) -> None:
    global _diag_path
    from app.core import platform_paths
    Path(data_directory).mkdir(parents=True, exist_ok=True)
    platform_paths.configure_data_dir(data_directory)
    platform_paths.configure_resource_dir(resource_directory)
    base = Path(diagnostic_directory) if diagnostic_directory else Path(data_directory) / "diagnostics"
    _diag_path = base / "renderer-python.log"
    _diag("INFO", "SESSION", "Bridge Python configurado")


def surface_created() -> str:
    global _renderer, _diag_surface_generation, _diag_frame_count, _diag_last_health
    _diag_surface_generation += 1
    _diag_frame_count = 0
    _diag_last_health = 0.0
    _diag("INFO", "GLES_CONTEXT", f"Superficie EGL creada/restaurada · generación={_diag_surface_generation}")
    _diag("INFO", "GLES", "Creación de contexto y renderer iniciada")
    try:
        from app.android_gles_api import AndroidGLES3
        from app.viewer3d.android_renderer import GLES3Renderer
        _renderer = GLES3Renderer(AndroidGLES3())
        _renderer.initialize()
        init_errors = _renderer.check_gl_errors("initialize")
        _diag("INFO", "GLES", "Shaders, programas y estado inicializados")
        for error in init_errors:
            _diag("ERROR", "GLES", error)
        if _last_path:
            return open_map(_last_path)
        return "Renderer OpenGL ES 3.0 listo · abre un mapa BT3 o TTT"
    except Exception:
        _diag("ERROR", "GLES", "Fallo al crear/inicializar renderer", exc_info=True)
        raise


def surface_changed(width: int, height: int) -> None:
    if _renderer is not None:
        try:
            _renderer.resize(width, height)
            _diag("INFO", "GLES", f"Viewport actualizado: {width}x{height}")
        except Exception:
            _diag("ERROR", "GLES", "Fallo al redimensionar viewport", exc_info=True)
            raise


def draw_frame() -> None:
    global _diag_frame_count, _diag_last_health
    if _renderer is not None:
        import time
        global _diag_last_lighting_error, _diag_last_render_error
        try:
            lighting_preview_step()
        except Exception as error:
            now = time.monotonic()
            signature = f"{type(error).__name__}: {error}"
            previous, previous_at = _diag_last_lighting_error
            if signature != previous or now - previous_at >= 5.0:
                _diag("ERROR", "LIGHTING", "Fallo en paso progresivo de iluminación", exc_info=True)
                _diag_last_lighting_error = (signature, now)
        try:
            render_started = time.monotonic()
            _renderer.render()
            render_elapsed = time.monotonic() - render_started
            _diag_frame_count += 1
            if render_elapsed >= 0.100:
                global _diag_last_slow_frame
                if render_started - _diag_last_slow_frame >= 2.0:
                    scene = getattr(_renderer, "scene", None)
                    camera_state = getattr(_renderer, "camera", None)
                    camera_summary = (f"yaw={getattr(camera_state, 'yaw', 0.0):.3f}, pitch={getattr(camera_state, 'pitch', 0.0):.3f}, distance={getattr(camera_state, 'distance', 0.0):.3f}" if camera_state is not None else "sin_camara")
                    vertices = getattr(scene, "vertices", None) if scene is not None else None
                    indices = getattr(scene, "indices", None) if scene is not None else None
                    vertex_count = len(vertices) if vertices is not None else 0
                    index_count = len(indices) if indices is not None else 0
                    draw_count = len(getattr(scene, "draws", ())) if scene is not None else 0
                    _diag("WARNING", "RENDER_PERFORMANCE", f"Frame lento: {render_elapsed*1000:.1f}ms · vertices={vertex_count}, indices={index_count}, draws={draw_count}, gpu_textures={len(getattr(_renderer, 'textures', ()))}, water_layers={len(getattr(_renderer, 'water_layers', ()))}, viewport={_renderer.width}x{_renderer.height}, {camera_summary}")
                    _diag_last_slow_frame = render_started
            errors = _renderer.check_gl_errors("frame") if hasattr(_renderer, "check_gl_errors") else []
            now = __import__("time").monotonic()
            if errors:
                for code in errors:
                    key = str(code)
                    previous = _diag_last_gl_error.get(key, 0.0)
                    if now - previous >= 5.0:
                        _diag("ERROR", "GLES", f"glGetError={code} durante renderizado")
                        _diag_last_gl_error[key] = now
            global _diag_last_health_frames
            if _diag_last_health == 0.0:
                scene = getattr(_renderer, "scene", None)
                draws = len(getattr(scene, "draws", ())) if scene is not None else 0
                triangles = len(getattr(scene, "indices", ())) // 3 if scene is not None else 0
                gpu_textures = len(getattr(_renderer, "textures", ()))
                _diag("INFO", "RENDER", f"Primer frame correcto: draws={draws}, triangles={triangles}, gpu_textures={gpu_textures}, viewport={_renderer.width}x{_renderer.height}")
                _diag_last_health = now
                _diag_last_health_frames = _diag_frame_count
            elif now - _diag_last_health >= 10.0:
                scene = getattr(_renderer, "scene", None)
                draws = len(getattr(scene, "draws", ())) if scene is not None else 0
                triangles = len(getattr(scene, "indices", ())) // 3 if scene is not None else 0
                elapsed = max(0.001, now - _diag_last_health)
                sampled_frames = _diag_frame_count - _diag_last_health_frames
                fps = sampled_frames / elapsed
                gpu_textures = len(getattr(_renderer, "textures", ()))
                _diag("INFO", "RENDER", f"Salud del visor: frames_total={_diag_frame_count}, frames_muestra={sampled_frames}, fps={fps:.1f}, draws={draws}, triangles={triangles}, gpu_textures={gpu_textures}, viewport={_renderer.width}x{_renderer.height}")
                _diag_last_health = now
                _diag_last_health_frames = _diag_frame_count
        except Exception as error:
            now = time.monotonic()
            signature = f"{type(error).__name__}: {error}"
            previous, previous_at = _diag_last_render_error
            if signature != previous or now - previous_at >= 5.0:
                _diag("ERROR", "RENDER", "Excepción no controlada durante draw_frame", exc_info=True)
                _diag_last_render_error = (signature, now)
            raise


def _parse_map(data: bytes, fmt: str):
    if fmt == "BT3":
        from app.core.BT3 import bma3_BT3
        return bma3_BT3.parse(data, load_vertices=True)
    from app.core import bma7
    return bma7.parse(data, load_vertices=True)


def _sync_texture_animations():
    """Sincroniza asignaciones UTX BT3 con el renderer Android."""
    if _renderer is None or not hasattr(_renderer, "set_texture_animations"):
        return
    animations = []
    if _format == "BT3" and _model is not None:
        from app.core.BT3 import bma3_BT3
        parsed = bma3_BT3.parse(_model.data, load_vertices=False)
        cycles_by_offset = {int(item.offset): item for item in parsed.utx}
        subgroups_by_key = {}
        for subgroup in parsed.subgroups:
            key = (int(subgroup.group), int(subgroup.index))
            subgroups_by_key[key] = subgroup
            cycle = cycles_by_offset.get(int(subgroup.utx_off)) if subgroup.utx_off else None
            if cycle is None or not cycle.refs:
                continue
            animations.append({
                "group": key[0],
                "subgroup": key[1],
                "kind": int(cycle.kind),
                "value": float(cycle.value),
                "refs": [int(ref) for ref in cycle.refs],
            })
        # UTX assignment can also change the subgroup's base texture. Keep
        # the already-uploaded scene in sync without rebuilding its geometry.
        if _renderer.scene is not None:
            for draw in _renderer.scene.draws:
                part = getattr(draw, "part", None)
                if part is None:
                    continue
                subgroup = subgroups_by_key.get((
                    int(part.group), int(part.subgroup)
                ))
                if subgroup is not None:
                    draw.tex = int(subgroup.tex_index)
            from app.viewer3d.scene import refrescar_alpha
            refrescar_alpha(_renderer.scene)
    _renderer.set_texture_animations(animations)


def _build_scene():
    from app.viewer3d import scene
    build_started = __import__("time").monotonic()
    built = scene.build(_model)
    _diag("INFO", "SCENE_BUILD", f"Escena reconstruida: draws={len(built.draws)}, vertices={len(getattr(built, 'vertices', ()))}, indices={len(getattr(built, 'indices', ()))}, ms={int((__import__('time').monotonic()-build_started)*1000)}")
    if not built.draws:
        raise ValueError("El mapa editado ya no contiene geometría visible.")
    # Rebuilding geometry after an edit must not make the camera follow the
    # edited map bounds. set_scene() resets the camera for newly opened maps;
    # edits instead preserve the user's current view.
    camera_target = _renderer.camera.target.copy()
    camera_distance = _renderer.camera.distance
    _renderer.set_scene(built)
    _renderer.camera.target = camera_target
    _renderer.camera.distance = camera_distance
    _sync_texture_animations()



def _water_mapd_entry():
    """Localiza el bloque MAPD original que almacena los tintes BT3 de Agua/Lava."""
    from app.core import mapd
    entries = getattr(_container, "entries", []) if _container is not None else []
    for index, entry in enumerate(entries):
        data = bytes(getattr(entry, "data", b""))
        if mapd.valid(data):
            return index, data
    return None, None


def _sync_water_renderer() -> None:
    """Sincroniza capas MDL3 y normales BT3 con el renderer GLES."""
    if _renderer is None or not hasattr(_renderer, "set_water"):
        return
    if _format != "BT3" or _container is None:
        _renderer.set_water([], [])
        return
    entries = getattr(_container, "entries", [])
    if len(entries) <= 12:
        _renderer.set_water([], [])
        return
    from app.core.BT3 import agua_BT3
    from app.viewer3d import scene
    data = bytes(getattr(entries[12], "data", b""))
    if not agua_BT3.valid(data):
        _renderer.set_water([], [])
        return
    model = agua_BT3.parse(data)
    layers = agua_BT3.mallas(model, scene.conv_array)
    images = agua_BT3.imagenes(model)
    for layer in layers:
        texture = int(layer.get("tex", -1))
        layer["img"] = images[texture] if 0 <= texture < len(images) else None
    normals = []
    if len(entries) > 9:
        normal_data = bytes(getattr(entries[9], "data", b""))
        if normal_data:
            try:
                normals = agua_BT3.relieve(normal_data)
            except Exception:
                normals = []
    _renderer.set_water(layers, normals)
    mapd_index, mapd_data = _water_mapd_entry()
    if mapd_data is not None:
        from app.core import mapd
        colors = mapd.luz_agua(mapd_data) or {}
        surface = colors.get("superficie")
        relief = colors.get("relieve")
        _renderer.set_water_tints(
            tuple(float(v) / 255.0 for v in surface[:3]) if surface else None,
            tuple(float(v) / 255.0 for v in relief[:3]) if relief else None,
        )


def _open_map_impl(path: str) -> str:
    _water_undo_stack.clear()
    _texture_undo_stack.clear()
    global _last_path, _container, _entry_index, _model, _format, _selected_part, _selected_parts, _vertex_editor, _vertex_editor_snap
    if _renderer is None:
        raise RuntimeError("El visor todavía no está preparado.")
    from app.core import formato
    fmt, container, entry, model = formato.abrir(path, load_vertices=True)
    _diag("INFO", "MAP_LOAD", f"Contenedor leído y formato detectado: {fmt}, entry={entry.index}, parts={len(model.parts)}, textures={len(model.textures)}")
    built_scene = __import__("app.viewer3d.scene", fromlist=["build"]).build(model)
    _diag("INFO", "MAP_LOAD", f"Escena construida: draws={len(built_scene.draws)}, triangles={len(built_scene.indices) // 3}")
    if not built_scene.draws:
        raise ValueError("El archivo se reconoce, pero no contiene geometría visible.")
    # Cambiar de mapa debe descartar cualquier estado visual heredado.
    # La selección se establece usando el modelo NUEVO, nunca el anterior.
    _renderer.hidden_parts.clear()
    _renderer.reflection_winding_unsafe = False
    import time
    upload_started = time.monotonic()
    _renderer.set_scene(built_scene)
    _diag("INFO", "GLES_UPLOAD", f"Escena enviada al renderer: gpu_textures={len(getattr(_renderer, 'textures', ()))}, ms={int((time.monotonic()-upload_started)*1000)}")
    check_gl_errors = getattr(_renderer, "check_gl_errors", None)
    if callable(check_gl_errors):
        for error in check_gl_errors("map_scene_upload"):
            _diag("ERROR", "GLES", error)
    _last_path = path
    _container = container
    _entry_index = entry.index
    _model = model
    _format = fmt
    _sync_texture_animations()
    _sync_water_renderer()
    _selected_part = 0
    _selected_parts = set()
    _vertex_editor = None
    _vertex_editor_snap = False
    if hasattr(_renderer, "set_vertex_edit_overlay"):
        _renderer.set_vertex_edit_overlay(None, None, None)
    global _paint_buffer, _paint_vertex_count
    _paint_buffer = None
    _paint_vertex_count = 0
    _uv_undo_stack.clear()
    _uv_redo_stack.clear()
    global _collision_brushes, _collision_selected, _collision_selected_indices, _collision_edit_mode, _collision_target_ex, _collision_target_flag, _collision_backup, _collision_backup_removed_surfaces, _collision_removed_surfaces
    _collision_brushes = []
    _collision_selected = -1
    _collision_selected_indices = set()
    _collision_edit_mode = False
    _collision_target_ex = None
    _collision_target_flag = 0
    _collision_backup = None
    _collision_backup_removed_surfaces = None
    _collision_removed_surfaces.clear()
    global _zone_entry_index, _zone_data, _zone_grid, _zone_undo_stack, _zone_redo_stack
    _zone_entry_index = None
    _zone_data = None
    _zone_grid = None
    _zone_undo_stack = []
    _zone_redo_stack = []
    _renderer.collision_brush_lines = None
    _renderer.selected_collision_brush_lines = None
    _load_collision_brushes(model, fmt)
    global _lighting_lights, _lighting_settings, _lighting_motor, _lighting_backup, _lighting_active
    global _lighting_base_mask
    _lighting_lights = []
    _lighting_settings = None
    _lighting_motor = None
    _lighting_backup = None
    _lighting_base_mask = None
    _lighting_active = False
    global _lighting_include_sky, _lighting_excluded_parts, _lighting_selected_light
    _lighting_include_sky = False
    _lighting_excluded_parts = set()
    _lighting_selected_light = -1
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(None)
    first_part = model.parts[0] if model.parts else None
    _renderer.selected_part_key = None
    _renderer.selected_part_keys = set()
    if _renderer.initialized:
        _renderer._upload_lines()
    return (f"{fmt} · {len(model.parts)} partes · "
            f"{len(model.textures)} texturas · {len(built_scene.indices) // 3} triángulos · "
            + editor_status())


def open_map(path: str) -> str:
    import time
    started = time.monotonic()
    _diag("INFO", "MAP_LOAD", f"Inicio de carga: {Path(path).name}")
    try:
        result = _open_map_impl(path)
        scene = getattr(_renderer, "scene", None)
        source = Path(path)
        source_size = source.stat().st_size if source.is_file() else 0
        _diag("INFO", "MAP_LOAD", f"Carga completada: formato={_format}, partes={len(getattr(_model, 'parts', ()))}, texturas={len(getattr(_model, 'textures', ()))}, draws={len(getattr(scene, 'draws', ()))}, bytes={source_size}, ms={int((time.monotonic()-started)*1000)}")
        return result
    except Exception:
        _diag("ERROR", "MAP_LOAD", f"Falló la carga de {Path(path).name}", exc_info=True)
        raise


def editor_status() -> str:
    if _model is None or not _model.parts:
        return "Abre un mapa para habilitar las herramientas de edición."
    part = _model.parts[_selected_part]
    texture = int(part.tex_index)
    scope = "textura del subgrupo" if _format == "BT3" else "textura de la parte"
    return (f"Parte {_selected_part + 1}/{len(_model.parts)} · "
            f"Grupo {part.group} · {scope}: {texture + 1}/{max(1, len(_model.textures))}")


def select_part(delta: int) -> str:
    global _selected_part, _selected_parts
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    _selected_part = (_selected_part + int(delta)) % len(_model.parts)
    part = _model.parts[_selected_part]
    _selected_parts = {_selected_part}
    if _renderer is not None:
        _renderer.selected_part_key = (part.group, part.index)
        _renderer.selected_part_keys = {(part.group, part.index)}
        if _renderer.initialized:
            _renderer._upload_lines()
    return editor_status()


def select_all_parts() -> str:
    global _selected_part, _selected_parts
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    _selected_parts = set(range(len(_model.parts)))
    _selected_part = 0
    _sync_selection_visuals()
    return f"{len(_selected_parts)} partes seleccionadas."


def invert_part_selection() -> str:
    global _selected_part, _selected_parts
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    current = set(_selected_parts) if _selected_parts else (
        {_selected_part} if 0 <= _selected_part < len(_model.parts) else set()
    )
    _selected_parts = set(range(len(_model.parts))) - current
    _selected_part = min(_selected_parts) if _selected_parts else -1
    _sync_selection_visuals()
    return f"Selección invertida: {len(_selected_parts)} partes seleccionadas."


def change_texture(delta: int) -> str:
    global _model
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    if not _model.textures:
        raise RuntimeError("Este mapa no contiene texturas editables.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    indices = [i for i in indices if 0 <= i < len(_model.parts)]
    if not indices:
        raise RuntimeError("Selecciona al menos una parte.")
    data = _model.data
    changed = 0

    if _format == "BT3":
        from app.core.BT3 import bma3_BT3, compactor3_BT3
        for index in indices:
            part = _model.parts[index]
            subgroup = next(
                (item for item in _model.subgroups
                 if item.group == part.group and item.index == part.subgroup),
                None,
            )
            if subgroup is None:
                raise ValueError("No se encontró el subgrupo de una parte seleccionada.")
            texture = (int(part.tex_index) + int(delta)) % len(_model.textures)
            data = bma3_BT3.set_sub_textura(data, subgroup, texture)
            changed += 1
        parsed = bma3_BT3.parse(data, load_vertices=True)
        edited = compactor3_BT3.compact(parsed)
        _model = bma3_BT3.parse(edited, load_vertices=True)
    else:
        from app.core import bma7, compactor
        for index in indices:
            part = _model.parts[index]
            texture = (int(part.tex_index) + int(delta)) % len(_model.textures)
            data = bma7.set_part_texture(data, part, texture)
            changed += 1
        parsed = bma7.parse(data, load_vertices=True)
        edited = compactor.compact(parsed)
        _model = bma7.parse(edited, load_vertices=True)

    _record_texture_undo(_entry_index, "cambiar textura de partes")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _build_scene()
    _sync_selection_visuals()
    return f"Textura actualizada en {changed} partes · {editor_status()}"




def _selected_uv_vertices():
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    part = _model.parts[_selected_part]
    if part.dl is None or not part.dl.strips:
        raise ValueError("La parte seleccionada no contiene UV editables.")
    groups = {}
    seen_offsets = set()
    for strip in part.dl.strips:
        for vertex in strip.vertices:
            offset = int(vertex.offset)
            if offset in seen_offsets:
                continue
            seen_offsets.add(offset)
            raw_u, raw_v = vertex.raw_uv
            if raw_u is None or raw_v is None:
                raise ValueError("La parte contiene coordenadas UV incompletas.")
            key = (raw_u, raw_v, tuple(vertex.raw_pos))
            groups.setdefault(key, []).append(offset)
    vertices = [(tuple(offsets), raw_u, raw_v, raw_pos)
                for (raw_u, raw_v, raw_pos), offsets in groups.items()]
    if not vertices:
        raise ValueError("La parte seleccionada no contiene vértices UV.")
    return part, vertices


def uv_editor_status() -> str:
    part, vertices = _selected_uv_vertices()
    texture_index = int(part.tex_index)
    if not 0 <= texture_index < len(_model.textures):
        raise ValueError("La parte seleccionada no referencia una textura válida.")
    texture = _model.textures[texture_index]
    return (f"UV de parte {_selected_part + 1}/{len(_model.parts)} · "
            f"{len(vertices)} vértices · textura {texture_index + 1} "
            f"({int(texture.width)}×{int(texture.height)}) · "
            f"{'BT3 flotante' if _format == 'BT3' else 'TTT 16-bit'}")


def transform_selected_uv(mode: str, x: float = 0.0, y: float = 0.0) -> str:
    """Edita UV de la parte activa con el mismo almacenamiento BT3/TTT del editor PC."""
    import math
    import numpy as np
    from app.core import displaylist

    mode = str(mode).strip().lower()
    if mode not in {"move", "scale", "rotate", "mirror_u", "mirror_v", "snap"}:
        raise ValueError("Operación UV no reconocida.")
    x, y = float(x), float(y)
    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Los parámetros UV deben ser números finitos.")
    part, vertices = _selected_uv_vertices()
    texture_index = int(part.tex_index)
    if not 0 <= texture_index < len(_model.textures):
        raise ValueError("La parte seleccionada no referencia una textura válida.")
    texture = _model.textures[texture_index]
    width, height = int(texture.width), int(texture.height)
    if width <= 0 or height <= 0:
        raise ValueError("La textura tiene dimensiones inválidas.")

    for offsets, _, _, _ in vertices:
        for offset in offsets:
            required_end = offset + 40 if _format == "BT3" else offset + 4
            if offset < 0 or required_end > len(_model.data):
                raise ValueError(f"Un vértice UV apunta fuera del mapa (offset {offset}).")
    if _format == "BT3":
        points = np.asarray([[float(u), float(v)] for _, u, v, _ in vertices],
                            dtype=np.float64)
    else:
        points = np.asarray([[displaylist.raw_to_unit(u),
                              displaylist.raw_to_unit(v)]
                             for _, u, v, _ in vertices], dtype=np.float64)
    if not np.isfinite(points).all():
        raise ValueError("La parte contiene coordenadas UV no finitas.")

    center = points.mean(axis=0)
    if mode == "move":
        result = points + np.asarray([x / width, y / height], dtype=np.float64)
    elif mode == "scale":
        if x < 0.001 or y < 0.001 or x > 100.0 or y > 100.0:
            raise ValueError("La escala UV debe estar entre 0.001 y 100.")
        result = center + (points - center) * np.asarray([x, y], dtype=np.float64)
    elif mode == "rotate":
        if abs(x) > 36000.0:
            raise ValueError("La rotación UV excede el límite permitido.")
        angle = math.radians(x)
        cosine, sine = math.cos(angle), math.sin(angle)
        rotation = np.asarray([[cosine, -sine], [sine, cosine]])
        result = (points - center) @ rotation.T + center
    elif mode == "mirror_u":
        result = points.copy()
        result[:, 0] = 2.0 * center[0] - result[:, 0]
    elif mode == "mirror_v":
        result = points.copy()
        result[:, 1] = 2.0 * center[1] - result[:, 1]
    else:
        result = points.copy()
        result[:, 0] = np.round(result[:, 0] * width) / width
        result[:, 1] = np.round(result[:, 1] * height) / height

    edits = []
    for (offsets, raw_u, raw_v, _), (u, v) in zip(vertices, result):
        if _format == "BT3":
            if abs(float(u)) > 1.0e6 or abs(float(v)) > 1.0e6:
                raise ValueError("La transformación UV genera valores demasiado grandes.")
            edits.extend((offset, float(u), float(v)) for offset in offsets)
        else:
            encoded_u = displaylist.unit_to_raw(float(u))
            encoded_v = displaylist.unit_to_raw(float(v))
            edits.extend((offset, encoded_u, encoded_v) for offset in offsets)

    before = _uv_raw_snapshot(vertices)
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3
        edited = bma3_BT3.set_vertex_uvs(_model.data, edits)
    else:
        from app.core import bma7
        edited = bma7.set_vertex_uvs(_model.data, edits)
    _uv_undo_stack.append(before)
    if len(_uv_undo_stack) > 100:
        _uv_undo_stack.pop(0)
    _uv_redo_stack.clear()
    _commit_geometry_edit(edited)
    return f"UV actualizadas en {len(edits)} vértices · {uv_editor_status()}"


_uv_undo_stack = []
_uv_redo_stack = []


def _uv_raw_snapshot(vertices):
    if _format == "BT3":
        return [(float(raw_u), float(raw_v))
                for _, raw_u, raw_v, _ in vertices]
    return [(int(raw_u), int(raw_v))
            for _, raw_u, raw_v, _ in vertices]


def _uv_write_raw(edits):
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3
        edited = bma3_BT3.set_vertex_uvs(
            _model.data, [(offset, float(u), float(v)) for offset, u, v in edits])
    else:
        from app.core import bma7
        edited = bma7.set_vertex_uvs(
            _model.data, [(offset, int(u), int(v)) for offset, u, v in edits])
    _commit_geometry_edit(edited)


def _uv_apply_snapshot(snapshot):
    _, vertices = _selected_uv_vertices()
    if len(snapshot) != len(vertices):
        raise ValueError("El historial UV no coincide con la parte activa.")
    edits = []
    for (offsets, _, _, _), (u, v) in zip(vertices, snapshot):
        edits.extend((offset, u, v) for offset in offsets)
    _uv_write_raw(edits)
    return uv_editor_payload()


def uv_editor_payload() -> str:
    """Devuelve textura, vértices UV agrupados y aristas para el lienzo Android."""
    import base64
    import io
    import json
    from app.core import displaylist
    from app.viewer3d.scene import _decodificador

    part, vertices = _selected_uv_vertices()
    texture_index = int(part.tex_index)
    if not 0 <= texture_index < len(_model.textures):
        raise ValueError("La parte seleccionada no referencia una textura válida.")
    texture = _model.textures[texture_index]
    width, height = int(texture.width), int(texture.height)
    if width <= 0 or height <= 0:
        raise ValueError("La textura tiene dimensiones inválidas.")

    groups = {}
    points = []
    offset_groups = []
    for offsets, raw_u, raw_v, raw_pos in vertices:
        if _format == "BT3":
            u, v = float(raw_u), float(raw_v)
        else:
            u, v = displaylist.raw_to_unit(raw_u), displaylist.raw_to_unit(raw_v)
        groups[(raw_u, raw_v, tuple(raw_pos))] = len(points)
        points.append([float(u), float(v)])
        offset_groups.append(list(offsets))

    edges = set()
    for strip in part.dl.strips:
        local = []
        for vertex in strip.vertices:
            key = (vertex.raw_uv[0], vertex.raw_uv[1], tuple(vertex.raw_pos))
            local.append(groups.get(key))
        for a, b, c in strip.triangles():
            ids = (local[a], local[b], local[c])
            if None in ids:
                continue
            edges.add(tuple(sorted((ids[0], ids[1]))))
            edges.add(tuple(sorted((ids[1], ids[2]))))
            edges.add(tuple(sorted((ids[2], ids[0]))))

    decoder = _decodificador(_model)
    image, error = decoder(_model.data, texture)
    if image is None:
        raise ValueError(error or "No se pudo decodificar la textura de la parte.")
    buffer = io.BytesIO()
    rgba_image = image.convert("RGBA")
    try:
        rgba_image.save(buffer, format="PNG")
    finally:
        rgba_image.close()
        image.close()
    payload = {
        "part": int(_selected_part),
        "texture": texture_index,
        "width": width,
        "height": height,
        "format": _format,
        "image": base64.b64encode(buffer.getvalue()).decode("ascii"),
        "points": points,
        "groups": offset_groups,
        "edges": [list(edge) for edge in sorted(edges)],
    }
    return json.dumps(payload, separators=(",", ":"))


def set_uv_points_json(payload: str) -> str:
    import json
    import math
    from app.core import displaylist

    _, vertices = _selected_uv_vertices()
    edits_data = json.loads(str(payload))
    if not isinstance(edits_data, list) or len(edits_data) != len(vertices):
        raise ValueError("La lista de UV no coincide con la parte activa.")
    edits = []
    for index, point in enumerate(edits_data):
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise ValueError("Cada punto UV debe contener U y V.")
        u, v = float(point[0]), float(point[1])
        if not math.isfinite(u) or not math.isfinite(v):
            raise ValueError("Las coordenadas UV deben ser finitas.")
        offsets = vertices[index][0]
        if _format == "BT3":
            if abs(u) > 1.0e6 or abs(v) > 1.0e6:
                raise ValueError("Las coordenadas UV superan el límite BT3.")
            edits.extend((offset, u, v) for offset in offsets)
        else:
            encoded_u = displaylist.unit_to_raw(u)
            encoded_v = displaylist.unit_to_raw(v)
            edits.extend((offset, encoded_u, encoded_v) for offset in offsets)

    before = _uv_raw_snapshot(vertices)
    _uv_write_raw(edits)
    _uv_undo_stack.append(before)
    if len(_uv_undo_stack) > 100:
        _uv_undo_stack.pop(0)
    _uv_redo_stack.clear()
    return uv_editor_payload()


def uv_editor_undo() -> str:
    if not _uv_undo_stack:
        raise RuntimeError("No hay cambios UV para deshacer.")
    _, vertices = _selected_uv_vertices()
    current = _uv_raw_snapshot(vertices)
    previous = _uv_undo_stack.pop()
    _uv_redo_stack.append(current)
    return _uv_apply_snapshot(previous)


def uv_editor_redo() -> str:
    if not _uv_redo_stack:
        raise RuntimeError("No hay cambios UV para rehacer.")
    _, vertices = _selected_uv_vertices()
    current = _uv_raw_snapshot(vertices)
    following = _uv_redo_stack.pop()
    _uv_undo_stack.append(current)
    return _uv_apply_snapshot(following)


def selected_texture_index() -> int:
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    index = int(_model.parts[_selected_part].tex_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("La parte seleccionada no referencia una textura válida.")
    return index


def selected_texture_info() -> str:
    index = selected_texture_index()
    texture = _model.textures[index]
    users = sum(1 for part in _model.parts if int(part.tex_index) == index)
    return (f"Textura {index + 1} · {int(texture.width)}×{int(texture.height)} · "
            f"{int(texture.n_colors)} colores · usada por {users} partes")




def _texture_problems(texture, data: bytes) -> list[str]:
    """Valida rangos para BT3 y los tamaños variables de paleta admitidos por TTT."""
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as texture_codec
        return texture_codec.check(texture, len(data))
    from app.core import builder
    problems = []
    colors = int(texture.n_colors)
    width, height = int(texture.width), int(texture.height)
    expected = width * height // 2 if colors <= 16 else width * height
    if colors not in builder.PALETAS:
        problems.append(f"paleta TTT no soportada ({colors} colores)")
    if int(texture.pix_size) != expected:
        problems.append(f"tamaño de píxeles {texture.pix_size} != {expected}")
    if int(texture.pix_off) < 0 or int(texture.pix_off) + int(texture.pix_size) > len(data):
        problems.append("píxeles fuera del archivo")
    if colors and (int(texture.clut_off) < 0 or
                   int(texture.clut_off) + int(texture.clut_size) > len(data)):
        problems.append("CLUT fuera del archivo")
    if int(texture.clut_size) < colors * 4:
        problems.append("paleta incompleta")
    return problems



def _record_texture_undo(entry_index: int, label: str, before_data=None) -> None:
    """Guarda la entrada exacta antes de una operación de textura."""
    if _container is None:
        raise RuntimeError("No hay un paquete editable para registrar el cambio.")
    index = int(entry_index)
    entries = getattr(_container, "entries", None)
    if before_data is not None:
        before = bytes(before_data)
    elif entries is not None and 0 <= index < len(entries):
        before = bytes(getattr(entries[index], "data", b"") or b"")
    elif index == _entry_index and _model is not None:
        before = bytes(_model.data)
    else:
        raise IndexError("No se pudo obtener la entrada original para el historial.")
    _texture_undo_stack.append([str(label), index, before, None, False])
    del _texture_undo_stack[:-30]


def _finalize_texture_undo(entry_index: int) -> None:
    """Registra el estado posterior para impedir deshacer sobre ediciones ajenas."""
    entries = getattr(_container, "entries", None) if _container is not None else None
    if entries is None:
        return
    index = int(entry_index)
    current = getattr(entries[index], "data", None) if 0 <= index < len(entries) else None
    after = None if current is None else bytes(current)
    for record in reversed(_texture_undo_stack):
        if record[1] == index and record[3] is None:
            record[3] = after
            record[4] = True
            return


def undo_texture_edit() -> str:
    """Restaura la última entrada solo si no fue modificada después."""
    global _model
    if _container is None or not _texture_undo_stack:
        return "No hay cambios de textura para deshacer."
    label, index, before, expected_after, finalized = _texture_undo_stack[-1]
    entries = getattr(_container, "entries", None)
    if not finalized or entries is None or not 0 <= index < len(entries):
        _texture_undo_stack.clear()
        return "No se puede deshacer: no hay un estado posterior verificable."
    current = getattr(entries[index], "data", None)
    current = None if current is None else bytes(current)
    if current != expected_after:
        _texture_undo_stack.clear()
        return "No se puede deshacer: la entrada cambió después de la operación de textura."
    _texture_undo_stack.pop()
    _container.set_entry(index, before)
    if index == _entry_index:
        _model = _parse_map(before, _format)
        _build_scene()
        _sync_selection_visuals()
    return f"Cambio deshecho: {label}."


def sky_presets_payload() -> str:
    """Lista los presets de cielo incluidos en los recursos de la herramienta."""
    import base64
    import io
    import json
    from PIL import Image
    from app.core import cielos
    groups = []
    sky_indices = []
    if _model is not None and _model.parts:
        sky_parts = [part for part in _model.parts if int(getattr(part, "group", -1)) == 0]
        if not sky_parts:
            sky_parts = [_model.parts[0]]
        sky_indices = sorted({int(part.tex_index) for part in sky_parts if 0 <= int(part.tex_index) < len(_model.textures)})
    texture_rows = []
    if _model is not None:
        for index, texture in enumerate(_model.textures):
            texture_rows.append({
                "index": index,
                "width": int(getattr(texture, "width", 0)),
                "height": int(getattr(texture, "height", 0)),
                "users": sum(1 for part in _model.parts if int(getattr(part, "tex_index", -1)) == index),
                "sky": index in sky_indices,
            })
    for moment in cielos.momentos():
        files = []
        for filename in cielos.texturas(moment):
            image = cielos.imagen(filename)
            if image is None:
                continue
            try:
                width, height = image.size
                preview = image.copy()
                preview.thumbnail((112, 72), Image.Resampling.LANCZOS)
                buffer = io.BytesIO()
                preview.save(buffer, format="PNG")
                files.append({
                    "file": filename,
                    "label": cielos.etiqueta(filename),
                    "width": width,
                    "height": height,
                    "preview": base64.b64encode(buffer.getvalue()).decode("ascii"),
                })
                preview.close()
            finally:
                image.close()
        groups.append({"moment": moment, "files": files})
    return json.dumps({"moments": groups, "textures": texture_rows, "sky_indices": sky_indices}, ensure_ascii=False)


def apply_sky_preset(texture_index: int, filename: str) -> str:
    """Aplica un preset de cielo a la textura activa con los codecs nativos."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("El índice de textura está fuera de rango.")
    from PIL import Image
    from app.core import cielos
    allowed = {name for moment in cielos.momentos() for name in cielos.texturas(moment)}
    if str(filename) not in allowed:
        raise ValueError("El preset de cielo no pertenece a la biblioteca de la herramienta.")
    image = cielos.imagen(str(filename))
    if image is None:
        raise ValueError("No se pudo abrir el preset de cielo seleccionado.")
    try:
        original_width, original_height = image.size
        width, height = original_width, original_height
        limit = 1024 if _format == "BT3" else 512
        while max(width, height) > limit and width % 2 == 0 and height % 2 == 0:
            width //= 2
            height //= 2
        sizes = (8, 16, 32, 64, 128, 256, 512, 1024) if _format == "BT3" else (8, 16, 32, 64, 128, 256, 512)
        larger, smaller = max(width, height), min(width, height)
        if width <= 0 or height <= 0 or width not in sizes or height not in sizes or larger % smaller or larger // smaller not in (1, 2, 4):
            raise ValueError(
                f"El preset {filename} ({original_width}×{original_height}) no tiene una medida válida para {_format}."
            )
        colors = 256 if _format == "BT3" else int(cielos.COLORES)
        if _format == "BT3" and width < 16:
            raise ValueError("BT3 requiere al menos 16 píxeles de ancho para un cielo de 256 colores.")
        if (width, height) != image.size:
            rgba = image.convert("RGBA")
            resized = rgba.resize((width, height), Image.Resampling.LANCZOS)
            rgba.close()
            image.close()
            image = resized
        _record_texture_undo(_entry_index, f"aplicar preset de cielo {filename}")
        if _format == "BT3":
            from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
            table = ctex_BT3.tabla(_model.data, _model.textures)
            table[index] = ctex_BT3.nueva(width, height, colors, image)
            edited = compactor3_BT3.compact(_model, tex=table)
            parsed = bma3_BT3.parse(edited, load_vertices=True)
        else:
            from app.core import builder, bma7
            edited = builder.replace_texture(_model, index, image, width, height, colors)
            parsed = bma7.parse(edited, load_vertices=True)
    finally:
        image.close()
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return (f"Preset {filename} aplicado a textura {index + 1} · "
            f"{width}×{height} · {colors} colores")


def texture_library_payload() -> str:
    """Miniaturas y metadatos de las texturas estándar del mapa para Android."""
    import base64
    import io
    import json
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as texture_codec
    else:
        from app.core import textures as texture_codec

    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    entries = []
    for index, texture in enumerate(_model.textures):
        problems = _texture_problems(texture, _model.data)
        image = None
        error = "; ".join(problems) if problems else None
        if not problems:
            image, error = texture_codec.decode(_model.data, texture)
        preview = ""
        if image is not None:
            thumb = image.convert("RGBA")
            try:
                thumb.thumbnail((112, 112))
                buffer = io.BytesIO()
                thumb.save(buffer, format="PNG")
                preview = base64.b64encode(buffer.getvalue()).decode("ascii")
            finally:
                thumb.close()
                image.close()
        entries.append({
            "index": index,
            "width": int(texture.width),
            "height": int(texture.height),
            "colors": int(texture.n_colors),
            "bytes": int(texture.pix_size),
            "users": sum(1 for part in _model.parts if int(part.tex_index) == index),
            "preview": preview,
            "error": error or "",
        })
    return json.dumps({"format": _format, "textures": entries}, ensure_ascii=False)


def assign_texture_to_selection(texture_index: int) -> str:
    """Asigna una textura existente a las partes seleccionadas usando escritores BT3/TTT."""
    global _model
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    if _container is None or _entry_index is None:
        raise RuntimeError("El mapa no tiene una entrada editable.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("El índice de textura está fuera de rango.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    indices = [part_index for part_index in indices if 0 <= part_index < len(_model.parts)]
    if not indices:
        raise RuntimeError("Selecciona al menos una parte.")

    data = _model.data
    changed = 0
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3, compactor3_BT3
        subgroups = {}
        for part_index in indices:
            part = _model.parts[part_index]
            key = (int(part.group), int(part.subgroup))
            if key in subgroups:
                continue
            subgroup = next(
                (item for item in _model.subgroups
                 if int(item.group) == key[0] and int(item.index) == key[1]),
                None,
            )
            if subgroup is None:
                raise ValueError("No se encontró el subgrupo de una parte seleccionada.")
            subgroups[key] = subgroup
        for subgroup in subgroups.values():
            data = bma3_BT3.set_sub_textura(data, subgroup, index)
            changed += 1
        parsed = bma3_BT3.parse(data, load_vertices=True)
        edited = compactor3_BT3.compact(parsed)
        _model = bma3_BT3.parse(edited, load_vertices=True)
    else:
        from app.core import bma7, compactor
        for part_index in indices:
            part = _model.parts[part_index]
            data = bma7.set_part_texture(data, part, index)
            changed += 1
        parsed = bma7.parse(data, load_vertices=True)
        edited = compactor.compact(parsed)
        _model = bma7.parse(edited, load_vertices=True)

    _record_texture_undo(_entry_index, "asignar textura a selección")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _build_scene()
    _sync_selection_visuals()
    return (f"Textura {index + 1} asignada · {changed} "
            f"{'subgrupos' if _format == 'BT3' else 'partes'} actualizados · {editor_status()}")

def replace_texture_at(texture_index: int, path: str) -> str:
    """Reemplaza una textura concreta con el codec nativo del formato."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("El índice de textura está fuera de rango.")
    texture = _model.textures[index]
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as texture_codec
    else:
        from app.core import textures as texture_codec
    problems = _texture_problems(texture, _model.data)
    if problems:
        raise ValueError("La textura contiene datos inconsistentes: " + "; ".join(problems))
    from PIL import Image
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        image_size = getattr(image, "size", (int(texture.width), int(texture.height)))
        if image_size != (int(texture.width), int(texture.height)):
            resized = image.resize((int(texture.width), int(texture.height)), Image.Resampling.LANCZOS)
            image.close()
            image = resized
        if _format == "BT3":
            edited = texture_codec.replace(_model.data, texture, image)
        else:
            from app.core import builder
            edited = builder.replace_texture(
                _model, index, image, int(texture.width),
                int(texture.height), int(texture.n_colors)
            )
    finally:
        image.close()
    parsed = _parse_map(edited, _format)
    _record_texture_undo(_entry_index, "reemplazar textura")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {index + 1} reemplazada · {selected_texture_info()}"

def replace_selected_texture(path: str) -> str:
    return replace_texture_at(selected_texture_index(), path)


def export_texture_at(texture_index: int, path: str) -> str:
    """Exporta una textura concreta sin depender de la parte activa."""
    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("El índice de textura está fuera de rango.")
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as texture_codec
    else:
        from app.core import textures as texture_codec
    texture = _model.textures[index]
    problems = _texture_problems(texture, _model.data)
    if problems:
        raise ValueError("La textura contiene datos inconsistentes: " + "; ".join(problems))
    image, error = texture_codec.decode(_model.data, texture)
    if image is None:
        raise ValueError(error or "No se pudo decodificar la textura.")
    try:
        image.save(path, format="PNG")
    finally:
        image.close()
    return f"Textura {index + 1} exportada como PNG · {int(texture.width)}×{int(texture.height)}"


def export_selected_texture(path: str) -> str:
    return export_texture_at(selected_texture_index(), path)


def _validate_texture_settings(width: int, height: int, colors: int) -> None:
    """Aplica las mismas dimensiones y paletas admitidas por el editor de PC."""
    width, height, colors = int(width), int(height), int(colors)
    sizes = (8, 16, 32, 64, 128, 256, 512) if _format == "TTT" else (8, 16, 32, 64, 128, 256, 512, 1024)
    if width not in sizes or height not in sizes:
        maximum = 512 if _format == "TTT" else 1024
        raise ValueError(f"Ancho y alto deben ser tamaños admitidos entre 8 y {maximum}.")
    larger, smaller = max(width, height), min(width, height)
    if larger % smaller or larger // smaller not in (1, 2, 4):
        raise ValueError("La proporción debe ser 1:1, 1:2 o 1:4.")
    if _format == "BT3":
        if width < 32 or height < 32:
            raise ValueError("BT3 requiere dimensiones mínimas de 32×32 píxeles.")
        if colors not in (16, 256):
            raise ValueError("BT3 solo admite paletas de 16 o 256 colores.")
        if colors == 16 and not (width >= 128 and height >= 128 or width == height and width >= 32):
            raise ValueError("BT3 requiere al menos 128×128 para 16 colores, salvo texturas cuadradas desde 32×32.")
        if colors == 256 and width < 16:
            raise ValueError("BT3 requiere al menos 16 píxeles de ancho para 256 colores.")
    else:
        from app.core import builder
        if colors not in builder.PALETAS:
            raise ValueError("TTT admite paletas de 8, 16, 32, 64, 128 o 256 colores.")


def create_texture(path: str, width: int, height: int, colors: int) -> str:
    """Crea una textura usando el constructor/compactor original de BT3 o TTT."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    width, height, colors = int(width), int(height), int(colors)
    _validate_texture_settings(width, height, colors)
    from PIL import Image
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        if image.size != (width, height):
            resized = image.resize((width, height), Image.Resampling.LANCZOS)
            image.close()
            image = resized
        if _format == "BT3":
            from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
            table = ctex_BT3.tabla(_model.data, _model.textures)
            table.append(ctex_BT3.nueva(width, height, colors, image))
            edited = compactor3_BT3.compact(_model, tex=table)
            parsed = bma3_BT3.parse(edited, load_vertices=True)
        else:
            from app.core import builder, bma7
            edited, _new_index = builder.new_texture(_model, width, height, colors, image)
            parsed = bma7.parse(edited, load_vertices=True)
    finally:
        image.close()
    _record_texture_undo(_entry_index, "crear textura")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {len(_model.textures)} creada · {width}×{height} · {colors} colores"


def edit_texture_at(texture_index: int, width: int, height: int, colors: int) -> str:
    """Redimensiona y cambia la paleta de una textura con el pipeline nativo."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise ValueError("El índice de textura está fuera de rango.")
    width, height, colors = int(width), int(height), int(colors)
    _validate_texture_settings(width, height, colors)
    texture = _model.textures[index]
    from PIL import Image
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
        image, error = ctex_BT3.decode(_model.data, texture)
    else:
        from app.core import builder, bma7, textures as texture_codec
        problems = _texture_problems(texture, _model.data)
        if problems:
            raise ValueError("La textura contiene datos inconsistentes: " + "; ".join(problems))
        image, error = texture_codec.decode(_model.data, texture)
    if image is None:
        raise ValueError(error or "No se pudo decodificar la textura original.")
    try:
        if image.size != (width, height):
            resized = image.resize((width, height), Image.Resampling.LANCZOS)
            image.close()
            image = resized
        if _format == "BT3":
            table = ctex_BT3.tabla(_model.data, _model.textures)
            table[index] = ctex_BT3.nueva(width, height, colors, image)
            edited = compactor3_BT3.compact(_model, tex=table)
            parsed = bma3_BT3.parse(edited, load_vertices=True)
        else:
            edited = builder.replace_texture(_model, index, image, width, height, colors)
            parsed = bma7.parse(edited, load_vertices=True)
    finally:
        image.close()
    _record_texture_undo(_entry_index, "editar dimensiones y paleta")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {index + 1} editada · {width}×{height} · {colors} colores"


def delete_texture_at(texture_index: int, replacement_index: int) -> str:
    """Elimina una textura y remapea referencias mediante constructores originales."""
    global _model, _selected_part, _selected_parts
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    index, replacement = int(texture_index), int(replacement_index)
    count = len(_model.textures)
    if count <= 1:
        raise ValueError("El mapa debe conservar al menos una textura.")
    if not 0 <= index < count or not 0 <= replacement < count or replacement == index:
        raise ValueError("Elige una textura válida distinta de la que se eliminará.")
    keep = [i for i in range(count) if i != index]
    remap = dict((old, new) for new, old in enumerate(keep))
    remap[index] = remap[replacement]
    if _format == "BT3":
        import struct
        from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
        patched = bytearray(_model.data)
        for subgroup in _model.subgroups:
            mapped = remap.get(int(subgroup.tex_index), 0)
            struct.pack_into("<H", patched, int(subgroup.offset), mapped)
            struct.pack_into("<H", patched, int(subgroup.offset) + 12, mapped)
        parsed_before_compact = bma3_BT3.parse(bytes(patched), load_vertices=True)
        table = ctex_BT3.tabla(parsed_before_compact.data, parsed_before_compact.textures)
        table = [table[i] for i in keep]
        edited = compactor3_BT3.compact(parsed_before_compact, tex=table)
        parsed = bma3_BT3.parse(edited, load_vertices=True)
    else:
        from app.core import builder, bma7
        edited = builder.set_texture_set(_model, keep, remap)
        parsed = bma7.parse(edited, load_vertices=True)
    _record_texture_undo(_entry_index, "eliminar textura")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _selected_part = min(_selected_part, max(0, len(_model.parts) - 1))
    _selected_parts = set(i for i in _selected_parts if i < len(_model.parts))
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {index + 1} eliminada · reasignada a textura {replacement + 1} · quedan {len(_model.textures)}"



def delete_selected_texture(replacement_index: int) -> str:
    return delete_texture_at(selected_texture_index(), int(replacement_index))


def delete_textures(texture_indices, replacement_index: int) -> str:
    """Elimina varias texturas y remapea referencias con los escritores originales."""
    global _model, _selected_part, _selected_parts
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    if isinstance(texture_indices, str):
        import json
        texture_indices = json.loads(texture_indices)
    indices = sorted({int(value) for value in texture_indices})
    count = len(_model.textures)
    if not indices:
        raise ValueError("Selecciona al menos una textura para eliminar.")
    if any(index < 0 or index >= count for index in indices):
        raise ValueError("Hay índices de textura fuera de rango.")
    if count - len(indices) < 1:
        raise ValueError("El mapa debe conservar al menos una textura.")
    replacement = int(replacement_index)
    if not 0 <= replacement < count or replacement in indices:
        raise ValueError("La textura sustituta debe ser válida y no puede eliminarse.")
    removed = set(indices)
    keep = [index for index in range(count) if index not in removed]
    remap = {old: new for new, old in enumerate(keep)}
    target = remap[replacement]
    for index in indices:
        remap[index] = target
    if _format == "BT3":
        import struct
        from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
        patched = bytearray(_model.data)
        for subgroup in _model.subgroups:
            mapped = remap.get(int(subgroup.tex_index), target)
            struct.pack_into("<H", patched, int(subgroup.offset), mapped)
            struct.pack_into("<H", patched, int(subgroup.offset) + 12, mapped)
        parsed_before_compact = bma3_BT3.parse(bytes(patched), load_vertices=True)
        table = ctex_BT3.tabla(parsed_before_compact.data, parsed_before_compact.textures)
        edited = compactor3_BT3.compact(parsed_before_compact, tex=[table[i] for i in keep])
        parsed = bma3_BT3.parse(edited, load_vertices=True)
    else:
        from app.core import builder, bma7
        edited = builder.set_texture_set(_model, keep, remap)
        parsed = bma7.parse(edited, load_vertices=True)
    _record_texture_undo(_entry_index, "eliminar varias texturas")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _selected_part = min(_selected_part, max(0, len(_model.parts) - 1))
    _selected_parts = {index for index in _selected_parts if index < len(_model.parts)}
    _build_scene()
    _sync_selection_visuals()
    return (f"{len(indices)} texturas eliminadas · reasignadas a textura "
            f"{replacement + 1} · quedan {len(_model.textures)}")



def select_parts_using_texture(texture_index: int) -> str:
    """Selecciona todas las partes que usan una textura del mapa."""
    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    index = int(texture_index)
    if not 0 <= index < len(_model.textures):
        raise IndexError("Índice de textura fuera de rango.")
    matches = {i for i, part in enumerate(_model.parts)
               if int(part.tex_index) == index}
    global _selected_part
    _selected_parts.clear()
    if not matches:
        _sync_selection_visuals()
        return f"Ninguna parte utiliza la textura {index + 1}."
    _selected_parts.update(matches)
    _selected_part = min(matches)
    _sync_selection_visuals()
    return f"{len(matches)} partes seleccionadas: usan la textura {index + 1}."


def purge_unused_textures() -> str:
    """Elimina texturas no referenciadas con los compactadores originales."""
    global _model, _selected_part, _selected_parts
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    if len(_model.textures) <= 1:
        return "El mapa ya conserva el mínimo de una textura."
    if _format == "BT3":
        import struct
        from app.core.BT3 import bma3_BT3, ctex_BT3, compactor3_BT3
        used = {int(s.tex_index) for s in _model.subgroups}
        used.update(int(p.tex_index) for p in _model.parts)
        removed = [t.index for t in _model.textures if t.index not in used]
        if not removed or len(removed) >= len(_model.textures):
            return "No hay texturas sin usar que se puedan eliminar."
        keep = [t.index for t in _model.textures if t.index not in set(removed)]
        remap = {old: new for new, old in enumerate(keep)}
        patched = bytearray(_model.data)
        for subgroup in _model.subgroups:
            mapped = remap.get(int(subgroup.tex_index), 0)
            struct.pack_into("<H", patched, int(subgroup.offset), mapped)
            struct.pack_into("<H", patched, int(subgroup.offset) + 12, mapped)
        parsed = bma3_BT3.parse(bytes(patched), load_vertices=True)
        table = ctex_BT3.tabla(parsed.data, parsed.textures)
        compacted = compactor3_BT3.compact(parsed, tex=[table[i] for i in keep])
        parsed = bma3_BT3.parse(compacted, load_vertices=True)
    else:
        from app.core import builder, bma7
        compacted, removed = builder.purge_textures(_model)
        if not removed:
            return "No hay texturas sin usar."
        parsed = bma7.parse(compacted, load_vertices=True)
    _record_texture_undo(_entry_index, "purgar texturas sin uso")
    _container.set_entry(_entry_index, compacted)
    _finalize_texture_undo(_entry_index)
    _model = parsed
    _selected_part = min(_selected_part, max(0, len(_model.parts) - 1))
    _selected_parts = {i for i in _selected_parts if i < len(_model.parts)}
    _build_scene()
    _sync_selection_visuals()
    return f"{len(removed)} texturas sin usar eliminadas; quedan {len(_model.textures)}."


def align_selected(axis: str) -> str:
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    parts = [_model.parts[i] for i in indices if 0 <= i < len(_model.parts)]
    if len(parts) < 2:
        raise RuntimeError("Selecciona al menos dos partes para alinearlas.")
    axis_index = {"x": 0, "y": 1, "z": 2}.get(str(axis).lower())
    if axis_index is None:
        raise ValueError("Eje desconocido; usa X, Y o Z.")
    import numpy as np
    from app.core import geometry
    point_sets = [geometry.part_view_points(part) for part in parts]
    if any(not len(points) for points in point_sets):
        raise ValueError("Una de las partes seleccionadas no contiene vértices.")
    centers = [(points.min(axis=0) + points.max(axis=0)) * 0.5
               for points in point_sets]
    anchor = centers[0][axis_index]
    edited = _model.data
    for part, center in zip(parts[1:], centers[1:]):
        delta = np.zeros(3, dtype=np.float64)
        delta[axis_index] = anchor - center[axis_index]
        matrix = geometry.matrix("move", tuple(delta), center)
        if geometry.out_of_range(part, matrix):
            raise ValueError("La alineación supera el rango de coordenadas del formato.")
        edited, _ = geometry.transform_parts(edited, _model, [part], matrix)
    _commit_geometry_edit(edited)
    return f"{len(parts)} partes alineadas en el eje {axis.upper()}."



def _selected_geometry():
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    parts = [_model.parts[i] for i in indices if 0 <= i < len(_model.parts)]
    if not parts:
        raise RuntimeError("Selecciona al menos una parte.")
    from app.core import geometry
    point_sets = [geometry.part_view_points(part) for part in parts]
    if any(not len(points) for points in point_sets):
        raise ValueError("Una parte seleccionada no contiene vértices.")
    return geometry, parts, point_sets


def center_selected() -> str:
    geometry, parts, point_sets = _selected_geometry()
    import numpy as np
    points = np.concatenate(point_sets, axis=0)
    center = (points.min(axis=0) + points.max(axis=0)) * 0.5
    return transform_selected("move", *(-center).tolist())


def ground_selected() -> str:
    geometry, parts, point_sets = _selected_geometry()
    import numpy as np
    lowest = min(float(points[:, 2].min()) for points in point_sets)
    return transform_selected("move", 0.0, 0.0, -lowest)


def snap_selected(step: float) -> str:
    geometry, parts, point_sets = _selected_geometry()
    import math
    import numpy as np
    spacing = float(step)
    if not math.isfinite(spacing) or spacing <= 0.0 or spacing > 100000.0:
        raise ValueError("La cuadrícula debe ser mayor que cero y no superar 100000.")
    points = np.concatenate(point_sets, axis=0)
    center = (points.min(axis=0) + points.max(axis=0)) * 0.5
    target = np.round(center / spacing) * spacing
    delta = target - center
    return transform_selected("move", *delta.tolist())


def distribute_selected(axis: str) -> str:
    geometry, parts, point_sets = _selected_geometry()
    import numpy as np
    if len(parts) < 3:
        raise RuntimeError("Selecciona al menos tres partes para distribuirlas.")
    axis_index = {"x": 0, "y": 1, "z": 2}.get(str(axis).lower())
    if axis_index is None:
        raise ValueError("Eje desconocido; usa X, Y o Z.")
    centers = [
        (points.min(axis=0) + points.max(axis=0)) * 0.5
        for points in point_sets
    ]
    order = sorted(range(len(parts)), key=lambda i: float(centers[i][axis_index]))
    first = float(centers[order[0]][axis_index])
    last = float(centers[order[-1]][axis_index])
    spacing = (last - first) / (len(parts) - 1)
    items = []
    for rank, item_index in enumerate(order):
        points = point_sets[item_index].copy()
        delta = np.zeros(3, dtype=np.float64)
        delta[axis_index] = first + spacing * rank - centers[item_index][axis_index]
        moved = points + delta
        if geometry.points_out_of_range(moved, geometry.es_flotante(parts[item_index])):
            raise ValueError("La distribución supera el rango de coordenadas del formato.")
        items.append((parts[item_index], moved))
    edited, _ = geometry.set_parts(_model.data, _model, items)
    _commit_geometry_edit(edited)
    return f"{len(parts)} partes distribuidas uniformemente en el eje {axis.upper()}."



def reflect_selected(axis: str) -> str:
    geometry, parts, point_sets = _selected_geometry()
    import numpy as np
    axis_index = {"x": 0, "y": 1, "z": 2}.get(str(axis).lower())
    if axis_index is None:
        raise ValueError("Eje desconocido; usa X, Y o Z.")
    points = np.concatenate(point_sets, axis=0)
    pivot = (points.min(axis=0) + points.max(axis=0)) * 0.5
    factors = np.ones(3, dtype=np.float64)
    factors[axis_index] = -1.0
    matrix = geometry.matrix("scale", factors, pivot)
    for part in parts:
        if geometry.out_of_range(part, matrix):
            raise ValueError("El reflejo supera el rango de coordenadas del formato.")
    edited, _ = geometry.transform_parts(_model.data, _model, parts, matrix)
    _commit_geometry_edit(edited)
    # Keep all faces visible: a reflected mesh has inverted triangle winding.
    # Culling is global in this renderer, so it must remain off until another
    # map is opened; otherwise the reflected surfaces may disappear.
    if _renderer is not None:
        _renderer.backface_cull = False
        _renderer.reflection_winding_unsafe = True
    return (f"{len(parts)} partes reflejadas en el eje {axis.upper()}. "
            "Se desactivó el descarte de caras traseras para conservar su visibilidad.")



# Adaptación Android del EditorVertices original de escritorio.
_vertex_editor = None
_vertex_editor_snap = False


def vertex_editor_enable(enabled: bool = True) -> str:
    global _vertex_editor, _vertex_editor_snap
    if not enabled:
        vertex_editor_cancel()
        _vertex_editor = None
        if _renderer is not None:
            _renderer.set_vertex_edit_overlay(None, None)
        return "Editor de vértices desactivado."
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("Abre un mapa antes de editar vértices.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    keys = []
    for index in indices:
        if 0 <= index < len(_model.parts):
            part = _model.parts[index]
            keys.append((part.group, part.index))
    if not keys:
        raise RuntimeError("Selecciona una o varias partes del mapa.")
    from app.ui.vertices import EditorVertices
    _vertex_editor = EditorVertices(_model, _format, _renderer.scene, keys)
    if not len(_vertex_editor.puntos):
        _vertex_editor = None
        raise RuntimeError("Las partes seleccionadas no contienen vértices editables.")
    _vertex_editor_snap = False
    _vertex_editor_refresh()
    return f"Editor de vértices activo · {len(_vertex_editor.puntos)} vértices únicos."


def _vertex_editor_require():
    if _vertex_editor is None:
        raise RuntimeError("Activa primero el editor de vértices.")
    if _renderer is None or _renderer.scene is None:
        raise RuntimeError("El visor no está disponible.")
    return _vertex_editor


def _vertex_editor_refresh():
    if _vertex_editor is None or _renderer is None or _renderer.scene is None:
        return
    scene = _renderer.scene
    for row, point in zip(_vertex_editor.filas, _vertex_editor.puntos):
        if len(row):
            scene.vertices[row, 0:3] = point.astype("float32")
    unselected, selected, edges = _vertex_editor.capas()
    _renderer.set_vertex_edit_overlay(edges, selected, unselected)
    _renderer.refresh_vertices()


def vertex_editor_pick(x: float, y: float, additive: bool = False) -> str:
    editor = _vertex_editor_require()
    mvp = _renderer.camera.view_projection(
        _renderer.width, _renderer.height, _renderer.scene.radius
    )
    editor.pick(mvp, float(x), float(y), _renderer.width, _renderer.height,
                bool(additive))
    _vertex_editor_refresh()
    return f"{len(editor.sel)} vértices seleccionados."


def vertex_editor_box(x0: float, y0: float, x1: float, y1: float,
                      additive: bool = False) -> str:
    editor = _vertex_editor_require()
    from app.ui.vertices import _pantalla
    mvp = _renderer.camera.view_projection(
        _renderer.width, _renderer.height, _renderer.scene.radius
    )
    sx, sy, visible = _pantalla(
        editor.puntos, mvp, _renderer.width, _renderer.height
    )
    left, right = sorted((float(x0), float(x1)))
    top, bottom = sorted((float(y0), float(y1)))
    hits = set(
        __import__("numpy").nonzero(
            visible & (sx >= left) & (sx <= right) &
            (sy >= top) & (sy <= bottom)
        )[0].tolist()
    )
    editor.sel = editor.sel | hits if additive else hits
    _vertex_editor_refresh()
    return f"{len(editor.sel)} vértices seleccionados por recuadro."


def vertex_editor_select_all(deselect: bool = False) -> str:
    editor = _vertex_editor_require()
    editor.seleccionar_todo(bool(deselect))
    _vertex_editor_refresh()
    return f"{len(editor.sel)} vértices seleccionados."


def vertex_editor_set_snap(enabled: bool) -> str:
    global _vertex_editor_snap
    _vertex_editor_require()
    _vertex_editor_snap = bool(enabled)
    return "Imán de vértices activado." if enabled else "Imán de vértices desactivado."


def vertex_editor_transform(mode: str, x: float, y: float, z: float,
                            axis: int = 2) -> str:
    editor = _vertex_editor_require()
    if not editor.sel:
        raise RuntimeError("Selecciona primero los vértices que quieres transformar.")
    import math
    import numpy as np
    from app.core import geometry
    values = tuple(float(v) for v in (x, y, z))
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Los valores de transformación deben ser finitos.")
    mode = str(mode).lower()
    if mode == "move":
        matrix = geometry.matrix("move", values, editor.pivote())
    elif mode == "scale":
        if any(v <= 0.001 or v > 1000.0 for v in values):
            raise ValueError("La escala debe estar entre 0.001 y 1000.")
        matrix = geometry.matrix("scale", values, editor.pivote())
    elif mode == "rotate":
        axis = int(axis)
        if axis not in (0, 1, 2) or abs(values[0]) > 36000:
            raise ValueError("Ángulo o eje de rotación no válido.")
        matrix = geometry.matrix("rotate", (values[0], axis), editor.pivote())
    else:
        raise ValueError("Transformación desconocida.")
    editor.empezar()
    snap = None
    if _vertex_editor_snap:
        snap = (
            _renderer.camera.view_projection(
                _renderer.width, _renderer.height, _renderer.scene.radius
            ),
            _renderer.width, _renderer.height, editor.candidatos_iman()
        )
    editor.transformar(matrix, snap)
    _vertex_editor_refresh()
    return f"{len(editor.sel)} vértices previsualizados."


def _vertex_editor_build_map(changes):
    if _format == "BT3":
        from app.core.BT3 import compactor3_BT3
        replacements = {}
        for key, triangles in changes.items():
            group, part_index = key
            part = _model.groups[group].parts[part_index]
            replacements[part.record_off] = __import__(
                "app.core.malla", fromlist=["geometria"]
            ).geometria("BT3", triangles, ext=part.dl.ext)
        return compactor3_BT3.compact(_model, replacements), True
    from app.core import builder, bma7, compactor, malla
    plan = builder.plan_from(_model)
    for (group, part_index), triangles in changes.items():
        plan[group][part_index]["dl"] = malla.geometria("TTT", triangles)
    rebuilt = builder.build(_model, plan)
    parsed = bma7.parse(rebuilt)
    compacted = compactor.compact(parsed)
    if not compactor.verify(bma7.parse(rebuilt), bma7.parse(compacted)):
        return rebuilt, False
    return compacted, True


def vertex_editor_apply(delete_selected: bool = False) -> str:
    global _vertex_editor
    editor = _vertex_editor_require()
    if not editor.sel:
        raise RuntimeError("No hay vértices seleccionados.")
    count = len(editor.sel)
    changes = editor.resultado(borrar=bool(delete_selected))
    if any(not triangles for triangles in changes.values()):
        raise ValueError("La operación dejaría una parte sin triángulos; cancela y elimina la parte completa.")
    edited, already_compacted = _vertex_editor_build_map(changes)
    selected_keys = set(editor.claves)
    _commit_geometry_edit(edited, already_compacted=already_compacted)
    # El editor original vuelve a crear EditorVertices tras escribir el mapa.
    from app.ui.vertices import EditorVertices
    keys = [
        (part.group, part.index) for part in _model.parts
        if (part.group, part.index) in selected_keys
    ]
    _vertex_editor = EditorVertices(_model, _format, _renderer.scene, keys)
    if _renderer is not None:
        _vertex_editor_refresh()
    return (f"{count} vértices eliminados." if delete_selected
            else f"Transformación aplicada a {count} vértices.")


def vertex_editor_cancel() -> str:
    global _vertex_editor
    if _vertex_editor is None:
        return "No hay una transformación de vértices pendiente."
    _vertex_editor.cancelar()
    _vertex_editor._base = None
    _vertex_editor_refresh()
    return "Transformación de vértices cancelada."


def edit_selected_vertex(vertex_number: int, x: float, y: float, z: float) -> str:
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    index = int(_selected_part)
    part = _model.parts[index]
    from app.core import geometry
    import numpy as np
    vertices = geometry.part_vertices(part)
    vertex_index = int(vertex_number) - 1
    if vertex_index < 0 or vertex_index >= len(vertices):
        raise ValueError(f"El vértice debe estar entre 1 y {len(vertices)}.")
    points = geometry.part_view_points(part).copy()
    target = np.asarray([float(x), float(y), float(z)], dtype=np.float64)
    if not np.isfinite(target).all():
        raise ValueError("Las coordenadas deben ser números finitos.")
    points[vertex_index] = target
    if geometry.points_out_of_range(points, geometry.es_flotante(part)):
        raise ValueError("La posición supera el rango de coordenadas del formato.")
    edited, _ = geometry.set_parts(_model.data, _model, [(part, points)])
    _commit_geometry_edit(edited)
    return f"Vértice {vertex_index + 1} actualizado en la parte {index + 1}."


# Ajustes equivalentes a PaintTab de escritorio.
_paint_color = (143, 143, 143)
_paint_radius = 60
_paint_force = 0.60
_paint_mode = "mezclar"
_paint_paint_opacity = False
_paint_opacity = 100
_paint_only_facing = True
_paint_only_selection = False
_paint_buffer = None
_paint_vertex_count = 0


def configure_paint_brush(red: int, green: int, blue: int,
                          radius: int = 60, force: int = 60,
                          mode: str = "mezclar", paint_opacity: bool = False,
                          opacity: int = 100, only_facing: bool = True,
                          only_selection: bool = False) -> str:
    """Configura el pincel con los rangos y modos del PaintTab de PC."""
    global _paint_color, _paint_radius, _paint_force, _paint_mode
    global _paint_paint_opacity, _paint_opacity
    global _paint_only_facing, _paint_only_selection
    channels = (red, green, blue)
    try:
        rgb = tuple(int(value) for value in channels)
        radius = int(radius)
        force = int(force)
        opacity = int(opacity)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Los canales, radio, fuerza y opacidad deben ser enteros.")
    if any(value < 0 or value > 255 for value in rgb):
        raise ValueError("Los canales RGB deben estar entre 0 y 255.")
    if not 6 <= radius <= 400:
        raise ValueError("El radio del pincel debe estar entre 6 y 400 píxeles.")
    if not 1 <= force <= 100:
        raise ValueError("La fuerza debe estar entre 1 y 100 por ciento.")
    if not 0 <= opacity <= 100:
        raise ValueError("La opacidad debe estar entre 0 y 100 por ciento.")
    allowed_modes = {"mezclar", "aclarar", "oscurecer", "suavizar"}
    if mode not in allowed_modes:
        raise ValueError("Modo de mezcla no disponible en el editor original.")
    from app.core import vpaint
    _paint_color = tuple(int(value) for value in vpaint.cuantizar(rgb))
    _paint_radius = radius
    _paint_force = force / 100.0
    _paint_mode = mode
    _paint_paint_opacity = bool(paint_opacity)
    _paint_opacity = opacity
    _paint_only_facing = bool(only_facing)
    _paint_only_selection = bool(only_selection)
    return (f"Pincel configurado · RGB {_paint_color} · radio {radius}px · "
            f"fuerza {force}% · modo {mode} · "
            f"opacidad {'activa' if paint_opacity else 'sin modificar'} · "
            f"{'solo caras visibles' if only_facing else 'todas las caras'} · "
            f"{'limitado a selección' if only_selection else 'todas las partes visibles'}")


def paint_brush_status() -> str:
    return (f"Pincel {_paint_mode} · radio {_paint_radius}px · "
            f"fuerza {int(round(_paint_force * 100))}% · "
            f"opacidad {'activa' if _paint_paint_opacity else 'sin modificar'}")


def paint_stroke(x: float, y: float, first: bool = False) -> str:
    """Pinta bajo el dedo usando el mismo pincel de vpaint que el editor PC."""
    global _paint_buffer, _paint_vertex_count
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("Primero abre un mapa.")
    import math
    import numpy as np
    from app.core import vpaint
    from app.viewer3d import picking

    if first or _paint_buffer is None:
        _paint_buffer = bytearray(_model.data)
        _paint_vertex_count = 0
    if not math.isfinite(float(x)) or not math.isfinite(float(y)):
        raise ValueError("La posición del pincel no es válida.")

    sc = _renderer.scene
    selected_keys = {
        (_model.parts[i].group, _model.parts[i].index)
        for i in _selected_parts if 0 <= i < len(_model.parts)
    }
    draws = [
        draw for draw in sc.draws
        if (getattr(getattr(draw, "part", None), "group", None),
            getattr(getattr(draw, "part", None), "index", None))
        not in _renderer.hidden_parts
    ]
    if _paint_only_selection:
        if not selected_keys:
            return "Selecciona partes o desactiva «Limitar a la selección»."
        draws = [
            draw for draw in draws
            if (draw.part.group, draw.part.index) in selected_keys
        ]
    if not draws:
        return ""
    mvp = _renderer.camera.view_projection(
        _renderer.width, _renderer.height, sc.radius
    )
    hit = picking.pick(
        sc, draws, mvp, float(x), float(y),
        _renderer.width, _renderer.height,
    )
    if hit is None:
        return ""
    point = np.asarray(hit[2], dtype=np.float32)
    eye = _renderer.camera.eye()
    radius = _paint_radius / max(1, _renderer.height)
    distance = float(np.linalg.norm(point - eye))
    if _renderer.camera.orthographic:
        world_radius = radius * _renderer.camera.distance
    else:
        world_radius = (
            radius * 2.0 * math.tan(math.radians(_renderer.camera.fov) * 0.5)
            * distance
        )
    mask = vpaint.mascara(sc, draws)
    indices, weights = vpaint.pincel(
        sc, mask, point, world_radius, eye, _paint_only_facing
    )
    if indices is None or not len(indices):
        return ""
    color = _paint_color
    rgb = vpaint.aplicar(
        sc, indices, weights, color, _paint_mode, _paint_force
    )
    alpha = None
    if _paint_paint_opacity:
        nibble = int(round(_paint_opacity * 15.0 / 100.0))
        alpha = 0 if nibble == 0 else (nibble << 4) | 15
        alpha = vpaint.aplicar_alfa(
            sc, indices, weights, alpha, _paint_force
        )
    changes = vpaint.escribir(sc, indices, rgb, alpha)
    vpaint.volcar(_paint_buffer, changes)
    _paint_vertex_count += len(indices)
    if alpha is not None:
        from app.viewer3d import scene
        scene.refrescar_alpha(sc, draws)
    if _renderer.initialized:
        _renderer.refresh_colors()
    return ""


def end_paint_stroke() -> str:
    """Confirma todo el trazo como una sola edición del mapa."""
    global _paint_buffer, _paint_vertex_count
    if _paint_buffer is None:
        return ""
    edited = bytes(_paint_buffer)
    count = _paint_vertex_count
    _paint_buffer = None
    _paint_vertex_count = 0
    if count <= 0:
        return "El pincel no tocó ningún vértice."
    _commit_geometry_edit(edited)
    suffix = (
        " · BT3 guarda RGB; su formato no almacena alfa de vértice."
        if _format == "BT3" and _paint_paint_opacity else ""
    )
    return f"Trazo aplicado · {count} vértices procesados{suffix}"


def apply_vertex_rgba(red: int, green: int, blue: int, alpha: int = 255) -> str:
    """Rellena los vértices de las partes seleccionadas con RGBA.

    Conserva el pipeline de escritura original: TTT empaqueta RGBA en su
    palabra de color de 16 bits; BT3 escribe únicamente RGB en float32.
    """
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("Primero abre un mapa.")
    channels = (red, green, blue, alpha)
    try:
        values = tuple(int(value) for value in channels)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Los canales RGBA deben ser enteros entre 0 y 255.")
    if any(value < 0 or value > 255 for value in values):
        raise ValueError("Los canales RGBA deben estar entre 0 y 255.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    keys = {
        (_model.parts[i].group, _model.parts[i].index)
        for i in indices if 0 <= i < len(_model.parts)
    }
    if not keys:
        raise RuntimeError("Selecciona al menos una parte.")
    from app.core import vpaint
    import numpy as np
    vertex_indices = vpaint.vertices_de(_renderer.scene, keys)
    if not len(vertex_indices):
        raise ValueError("La selección no contiene vértices pintables.")
    rgb = np.tile(
        np.asarray(values[:3], dtype=np.float32) / 255.0,
        (len(vertex_indices), 1),
    )
    if _format == "BT3":
        edits = vpaint.escribir(_renderer.scene, vertex_indices, rgb)
        from app.core.BT3 import bma3_BT3
        edited = bma3_BT3.set_vertex_colors(_model.data, edits)
    elif _format == "TTT":
        edits = vpaint.escribir(
            _renderer.scene, vertex_indices, rgb, values[3]
        )
        from app.core import bma7
        edited = bma7.set_vertex_colors(_model.data, edits)
    else:
        raise ValueError("Formato de mapa desconocido.")
    _commit_geometry_edit(edited)
    suffix = (
        " · BT3 conserva RGB; su formato no almacena alfa de vértice."
        if _format == "BT3" and values[3] != 255 else ""
    )
    return (f"Color aplicado a {len(vertex_indices)} vértices · "
            f"RGBA {values[0]}, {values[1]}, {values[2]}, {values[3]}{suffix}")


def reset_selected_vertex_color() -> str:
    """Restaura el tono neutro original sin alterar la opacidad existente."""
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("Primero abre un mapa.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    keys = {
        (_model.parts[i].group, _model.parts[i].index)
        for i in indices if 0 <= i < len(_model.parts)
    }
    if not keys:
        raise RuntimeError("Selecciona al menos una parte.")
    from app.core import vpaint
    import numpy as np
    vertex_indices = vpaint.vertices_de(_renderer.scene, keys)
    if not len(vertex_indices):
        raise ValueError("La selección no contiene vértices pintables.")
    rgb = np.tile(
        np.asarray(vpaint.NEUTRO, dtype=np.float32) / 255.0,
        (len(vertex_indices), 1),
    )
    edits = vpaint.escribir(_renderer.scene, vertex_indices, rgb)
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3
    elif _format == "TTT":
        from app.core import bma7 as bma3_BT3
    else:
        raise ValueError("Formato de mapa desconocido.")
    edited = bma3_BT3.set_vertex_colors(_model.data, edits)
    _commit_geometry_edit(edited)
    return f"Tono base restaurado en {len(vertex_indices)} vértices; alfa conservado."


def export_map(path: str) -> str:
    import time
    started = time.monotonic()
    _diag("INFO", "MAP_EXPORT", f"Inicio de exportación: {Path(path).name}")
    try:
        if _container is None:
            raise RuntimeError("No hay un mapa abierto para exportar.")
        output = Path(path)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(_container.rebuild())
        result = f"Mapa exportado: {output.stat().st_size} bytes"
        _diag("INFO", "MAP_EXPORT", f"Exportación completada: bytes={output.stat().st_size}, ms={int((time.monotonic()-started)*1000)}")
        return result
    except Exception:
        _diag("ERROR", "MAP_EXPORT", "Falló la exportación", exc_info=True)
        raise



# Editor de zonas TTT: reutiliza el codec zones.parse/build del editor de PC.
_zone_entry_index = None
_zone_data = None
_zone_grid = None
_zone_undo_stack = []
_zone_redo_stack = []


def _zone_require():
    global _zone_entry_index, _zone_data, _zone_grid
    import numpy as np
    from app.core import zones
    if _format != "TTT":
        raise RuntimeError("El editor de Zonas es exclusivo de TTT.")
    if _container is None:
        raise RuntimeError("Primero abre un mapa TTT.")
    if _zone_entry_index is None or _zone_data is None or _zone_grid is None:
        entries = getattr(_container, "entries", None)
        if entries is None:
            raise RuntimeError("El contenedor no expone sus entradas.")
        for index, entry in enumerate(entries):
            data = getattr(entry, "data", b"")
            if zones.valid(data):
                _zone_entry_index = index
                _zone_data = bytes(data)
                _zone_grid = zones.parse(_zone_data)
                break
    if _zone_entry_index is None or _zone_grid is None:
        raise RuntimeError("Este paquete TTT no contiene una tabla de Zonas.")
    return zones, np


def zone_editor_payload() -> str:
    """Devuelve la tabla de zonas TTT, paleta y recuentos para el lienzo táctil."""
    import json
    zones, np = _zone_require()
    scene = getattr(_renderer, "scene", None) if _renderer is not None else None
    mask = np.ones((zones.SIDE, zones.SIDE), dtype=bool)
    background_png = ""
    bounds = None
    area = [0, 0, zones.SIDE, zones.SIDE]
    if scene is not None and scene.vertices is not None and len(scene.vertices):
        points = scene.vertices[:, :2]
        finite = np.isfinite(points).all(axis=1)
        points = points[finite]
        if len(points):
            low = points.min(axis=0)
            high = points.max(axis=0)
            bounds = [float(low[0]), float(low[1]),
                      float(high[0]), float(high[1])]
            for row in range(zones.SIDE):
                for col in range(zones.SIDE):
                    x0, z0, x1, z1 = zones.cell_to_world(col, row)
                    mask[row, col] = (
                        x1 > low[0] and x0 < high[0]
                        and z1 > low[1] and z0 < high[1]
                    )
            occupied = np.argwhere(mask)
            if len(occupied):
                row_min, col_min = occupied.min(axis=0)
                row_max, col_max = occupied.max(axis=0)
                area = [int(col_min), int(row_min),
                        int(col_max-col_min+1), int(row_max-row_min+1)]
            else:
                mask[:, :] = True
                area = [0, 0, zones.SIDE, zones.SIDE]
            try:
                from PIL import Image, ImageDraw
                import base64
                from io import BytesIO
                size = 256
                span = max(float(high[0]-low[0]), float(high[1]-low[1]), 1.0)
                image = Image.new("RGBA", (size, size), (20, 21, 24, 0))
                draw = ImageDraw.Draw(image, "RGBA")
                texture_arrays = []
                for texture_image in getattr(scene, "images", []):
                    if texture_image is None:
                        texture_arrays.append(None)
                    else:
                        texture_arrays.append(np.asarray(
                            texture_image.convert("RGBA"), dtype=np.uint8
                        ))
                triangles = []
                for item in scene.draws:
                    tri = scene.indices[item.start:item.start+item.count].reshape(-1, 3)
                    for indices in tri:
                        vertices = scene.vertices[indices]
                        triangles.append((float(vertices[:, 2].mean()), item, vertices))
                triangles.sort(key=lambda item: item[0])
                for _depth, item, vertices in triangles:
                    coords = []
                    for vertex in vertices:
                        px = (float(vertex[0])-float(low[0]))/span*size
                        py = size-(float(vertex[1])-float(low[1]))/span*size
                        coords.append((px, py))
                    texture_index = int(getattr(item, "tex", -1))
                    texture = texture_arrays[texture_index] if 0 <= texture_index < len(texture_arrays) else None
                    if texture is not None and texture.size:
                        uv = vertices[:, 3:5].mean(axis=0)
                        tx = int(float(uv[0])*texture.shape[1]) % texture.shape[1]
                        ty = int(float(uv[1])*texture.shape[0]) % texture.shape[0]
                        sampled = texture[ty, tx]
                        rgb = tuple(int(v) for v in sampled[:3])
                        alpha = int(sampled[3])
                    else:
                        rgb = tuple(int(max(0, min(255,
                            float(vertices[:, channel+5].mean())*255)))
                            for channel in range(3))
                        alpha = int(max(0, min(255,
                            float(vertices[:, 8].mean())*255)))
                    if alpha >= 32:
                        draw.polygon(coords, fill=rgb+(alpha,))
                stream = BytesIO()
                image.save(stream, format="PNG")
                background_png = base64.b64encode(stream.getvalue()).decode("ascii")
            except Exception:
                background_png = ""
    counts = zones.counts(_zone_grid[mask])
    return json.dumps({
        "available": True,
        "entry": int(_zone_entry_index),
        "grid": _zone_grid.astype(int).tolist(),
        "palette": [list(map(int, color)) for color in zones.palette(_zone_data)],
        "names": [zones.NAMES.get(i, str(i)) for i in range(16)],
        "counts": {str(key): int(value) for key, value in counts.items()},
        "canUndo": bool(_zone_undo_stack),
        "canRedo": bool(_zone_redo_stack),
        "mask": mask.astype(int).tolist(),
        "area": area,
        "bounds": bounds,
        "backgroundPng": background_png,
    }, separators=(",", ":"))


def set_zone_grid_json(payload: str) -> str:
    """Aplica un trazo completo, guardando un único estado de deshacer por trazo."""
    import json
    global _zone_data, _zone_grid, _zone_undo_stack, _zone_redo_stack
    zones, np = _zone_require()
    try:
        value = json.loads(payload)
        grid = np.asarray(value.get("grid"), dtype=np.int16)
    except Exception as exc:
        raise ValueError("La cuadrícula recibida no es válida.") from exc
    if grid.shape != (zones.SIDE, zones.SIDE):
        raise ValueError("La cuadrícula debe medir 64 × 64 celdas.")
    if bool((grid < 0).any()) or bool((grid > 15).any()):
        raise ValueError("Los identificadores de zona deben estar entre 0 y 15.")
    grid = grid.astype(np.uint8)
    if np.array_equal(grid, _zone_grid):
        return "No hay cambios en la tabla de Zonas."
    _zone_undo_stack.append(_zone_grid.copy())
    if len(_zone_undo_stack) > 60:
        _zone_undo_stack.pop(0)
    _zone_redo_stack.clear()
    edited = zones.build(_zone_data, grid)
    _container.set_entry(_zone_entry_index, edited)
    _zone_data = edited
    _zone_grid = grid
    return "Trazo de Zonas aplicado. Exporta el mapa para guardar el cambio."


def zone_editor_history(action: str) -> str:
    """Deshace o rehace trazos completos y devuelve el estado actualizado."""
    global _zone_data, _zone_grid, _zone_undo_stack, _zone_redo_stack
    zones, _np = _zone_require()
    action = str(action).lower()
    if action == "undo":
        if not _zone_undo_stack:
            return zone_editor_payload()
        _zone_redo_stack.append(_zone_grid.copy())
        _zone_grid = _zone_undo_stack.pop()
    elif action == "redo":
        if not _zone_redo_stack:
            return zone_editor_payload()
        _zone_undo_stack.append(_zone_grid.copy())
        _zone_grid = _zone_redo_stack.pop()
    else:
        raise ValueError("La acción de historial debe ser undo o redo.")
    _zone_data = zones.build(_zone_data, _zone_grid)
    _container.set_entry(_zone_entry_index, _zone_data)
    return zone_editor_payload()



# Agua/Lava BT3: operaciones del codec MDL3 original.
_WATER_ENTRY = 12


def _water_require():
    import json
    from app.core.BT3 import agua_BT3
    if _format != "BT3":
        raise RuntimeError("Agua/Lava es exclusivo de BT3.")
    if _container is None:
        raise RuntimeError("Primero abre un mapa BT3.")
    entries = getattr(_container, "entries", None)
    if entries is None or len(entries) <= _WATER_ENTRY:
        raise RuntimeError("El paquete no contiene la entrada MDL3 de Agua/Lava.")
    data = bytes(getattr(entries[_WATER_ENTRY], "data", b""))
    if not agua_BT3.valid(data):
        raise RuntimeError("Este mapa no contiene capas MDL3 de Agua/Lava.")
    return agua_BT3, agua_BT3.parse(data), data


def water_editor_payload() -> str:
    """Resumen editable de las capas BT3, agrupadas como en el panel de PC."""
    import json
    import numpy as np
    agua, model, _data = _water_require()
    groups = []
    for index, layer in enumerate(agua.mallas(model)):
        surface_ids = [int(v) for v in layer.get("superficies", [])]
        brightness, opacity = agua.tono(model, surface_ids)
        heights = [
            agua.vertices(model, model.superficies[sid])[:, 1]
            for sid in surface_ids if 0 <= sid < len(model.superficies)
        ]
        height = float(np.median(np.concatenate(heights))) if heights else 0.0
        groups.append({
            "index": index,
            "texture": int(layer.get("tex", 0)),
            "velocity": [float(v) for v in layer.get("vel", (0.0, 0.0))],
            "relief": bool(layer.get("relieve", False)),
            "surfaces": surface_ids,
            "triangles": int(sum(
                model.superficies[sid].n_tri for sid in surface_ids
                if 0 <= sid < len(model.superficies)
            )),
            "brightness": float(brightness),
            "opacity": float(opacity),
            "height": height,
        })
    mapd_index, mapd_data = _water_mapd_entry()
    colors = {}
    if mapd_data is not None:
        from app.core import mapd
        colors = mapd.luz_agua(mapd_data) or {}
    return json.dumps({
        "available": True,
        "color": {
            key: list(value) for key, value in colors.items()
            if key in ("superficie", "relieve") and value is not None
        },
        "layers": groups,
        "textureCount": len(model.texturas),
        "surfaceCount": len(model.superficies),
        "anomalies": list(model.anomalies),
    }, separators=(",", ":"))


def water_apply_group(group_index: int, payload: str) -> str:
    """Aplica propiedades de una capa con las funciones originales de agua_BT3."""
    import json
    agua, model, _data = _water_require()
    groups = agua.mallas(model)
    index = int(group_index)
    if not 0 <= index < len(groups):
        raise IndexError("La capa de Agua/Lava seleccionada ya no existe.")
    layer = groups[index]
    surface_ids = [int(v) for v in layer.get("superficies", [])]
    values = json.loads(payload)
    allowed = {int(v) for v in surface_ids}
    if not surface_ids or any(v not in allowed for v in surface_ids):
        raise ValueError("La selección de superficies no es válida.")
    if "velocity" in values:
        velocity = values["velocity"]
        if not isinstance(velocity, list) or len(velocity) != 2:
            raise ValueError("La velocidad requiere dos componentes.")
        agua.set_velocidad(model, surface_ids, float(velocity[0]), float(velocity[1]))
    if "brightness" in values or "opacity" in values:
        brightness = values.get("brightness")
        opacity = values.get("opacity")
        if brightness is not None and not 0 <= float(brightness) <= 255:
            raise ValueError("El brillo debe estar entre 0 y 255.")
        if opacity is not None and not 0 <= float(opacity) <= 128:
            raise ValueError("La opacidad debe estar entre 0 y 128.")
        agua.escalar_tono(
            model, surface_ids,
            gris=None if brightness is None else float(brightness),
            alfa=None if opacity is None else float(opacity),
        )
    if "relief" in values:
        agua.set_relieve(model, surface_ids, bool(values["relief"]))
    if "texture" in values:
        texture = int(values["texture"])
        if not 0 <= texture < len(model.texturas):
            raise ValueError("El índice de textura está fuera de rango.")
        agua.set_textura(model, surface_ids, texture)
    updated = agua.build(model)
    before = bytes(_container.entries[_WATER_ENTRY].data)
    if updated != before:
        _water_undo_stack.append(before)
        del _water_undo_stack[:-30]
        _container.set_entry(_WATER_ENTRY, updated)
        _sync_water_renderer()
    return water_editor_payload()


def water_apply_selected(payload: str, fallback_index: int = -1) -> str:
    """Aplica propiedades a todas las capas seleccionadas, igual que la selección múltiple de PC."""
    import json
    agua, model, _data = _water_require()
    if _renderer is None or not hasattr(_renderer, "water_selected"):
        raise RuntimeError("Selecciona una o más capas de Agua/Lava.")
    groups = agua.mallas(model)
    indices = sorted(int(v) for v in _renderer.water_selected if 0 <= int(v) < len(groups))
    if not indices and 0 <= int(fallback_index) < len(groups):
        indices = [int(fallback_index)]
    if not indices:
        raise RuntimeError("Selecciona una o más capas tocándolas en el visor o elige una capa en el panel.")
    surface_ids = sorted({
        int(sid) for index in indices
        for sid in groups[index].get("superficies", [])
        if 0 <= int(sid) < len(model.superficies)
    })
    if not surface_ids:
        raise RuntimeError("La selección no contiene superficies editables.")
    values = json.loads(payload)
    if "velocity" in values:
        velocity = values["velocity"]
        if not isinstance(velocity, list) or len(velocity) != 2:
            raise ValueError("La velocidad requiere dos componentes.")
        agua.set_velocidad(model, surface_ids, float(velocity[0]), float(velocity[1]))
    if "brightness" in values or "opacity" in values:
        brightness, opacity = values.get("brightness"), values.get("opacity")
        if brightness is not None and not 0 <= float(brightness) <= 255:
            raise ValueError("El brillo debe estar entre 0 y 255.")
        if opacity is not None and not 0 <= float(opacity) <= 128:
            raise ValueError("La opacidad debe estar entre 0 y 128.")
        agua.escalar_tono(model, surface_ids,
            gris=None if brightness is None else float(brightness),
            alfa=None if opacity is None else float(opacity))
    if "relief" in values:
        agua.set_relieve(model, surface_ids, bool(values["relief"]))
    if "texture" in values:
        texture = int(values["texture"])
        if not 0 <= texture < len(model.texturas):
            raise ValueError("El índice de textura está fuera de rango.")
        agua.set_textura(model, surface_ids, texture)
    updated = agua.build(model)
    before = bytes(_container.entries[_WATER_ENTRY].data)
    if updated != before:
        _water_undo_stack.append(before)
        del _water_undo_stack[:-30]
        _container.set_entry(_WATER_ENTRY, updated)
        _sync_water_renderer()
        if _renderer is not None and hasattr(_renderer, "set_water_selection"):
            _renderer.set_water_selection(set())
    return water_editor_payload()


def water_delete_selected(fallback_index: int = -1) -> str:
    """Elimina en bloque las capas seleccionadas y conserva la acción en el historial."""
    agua, model, _data = _water_require()
    if _renderer is None or not hasattr(_renderer, "water_selected"):
        raise RuntimeError("Selecciona una o más capas de Agua/Lava.")
    groups = agua.mallas(model)
    indices = sorted(int(v) for v in _renderer.water_selected if 0 <= int(v) < len(groups))
    if not indices and 0 <= int(fallback_index) < len(groups):
        indices = [int(fallback_index)]
    if not indices:
        raise RuntimeError("Selecciona una o más capas tocándolas en el visor o elige una capa en el panel.")
    remove = {
        int(sid) for index in indices
        for sid in groups[index].get("superficies", [])
    }
    textures, surfaces = agua.desmontar(model)
    remaining = [item for sid, item in enumerate(surfaces) if sid not in remove]
    if remaining:
        used = sorted({int(item["tex"]) for item in remaining})
        remap = {old: new for new, old in enumerate(used)}
        for item in remaining:
            item["tex"] = remap[int(item["tex"])]
        updated = agua.construir([textures[i] for i in used], remaining)
    else:
        updated = b""
    before = bytes(_container.entries[_WATER_ENTRY].data)
    if updated != before:
        _water_undo_stack.append(before)
        del _water_undo_stack[:-30]
    _container.set_entry(_WATER_ENTRY, updated)
    if hasattr(_renderer, "set_water_selection"):
        _renderer.set_water_selection(set())
    _sync_water_renderer()
    if not updated:
        return "Se eliminaron todas las capas seleccionadas de Agua/Lava."
    return water_editor_payload()


def water_select_at(x: float, y: float, additive: bool = False) -> str:
    """Selecciona una capa de Agua/Lava directamente en el visor GLES."""
    import json
    _water_require()
    if _renderer is None or not hasattr(_renderer, "water_hit_test"):
        raise RuntimeError("El visor no está preparado para seleccionar capas de agua.")
    picked = int(_renderer.water_hit_test(float(x), float(y)))
    current = set(getattr(_renderer, "water_selected", set()))
    if picked < 0:
        if not additive:
            current.clear()
    elif additive and picked in current:
        current.remove(picked)
    elif additive:
        current.add(picked)
    else:
        current = {picked}
    _renderer.set_water_selection(current)
    return json.dumps({
        "picked": picked,
        "selected": sorted(current),
    }, separators=(",", ":"))


def water_set_selection(action: str) -> str:
    """Administra selección múltiple de capas desde la categoría Agua/Lava."""
    import json
    agua, model, _data = _water_require()
    if _renderer is None or not hasattr(_renderer, "set_water_selection"):
        raise RuntimeError("El visor no admite selección de capas de Agua/Lava.")
    count = len(agua.mallas(model))
    current = set(getattr(_renderer, "water_selected", set()))
    if action == "all":
        selected = set(range(count))
    elif action == "invert":
        selected = set(range(count)) - current
    elif action == "clear":
        selected = set()
    else:
        raise ValueError("Acción de selección desconocida.")
    _renderer.set_water_selection(selected)
    return json.dumps({"selected": sorted(selected), "count": len(selected)},
                      separators=(",", ":"))


_water_undo_stack = []
_texture_undo_stack = []


def water_set_transform_mode(mode: str) -> str:
    """Activa el gizmo táctil para las capas Agua/Lava seleccionadas."""
    _water_require()
    if _renderer is None or not hasattr(_renderer, "set_water_transform_mode"):
        raise RuntimeError("El visor no admite gizmos de Agua/Lava.")
    if mode not in ("move", "rotate", "scale", "none"):
        raise ValueError("Modo de transformación desconocido.")
    if mode != "none" and not getattr(_renderer, "water_selected", set()):
        raise RuntimeError("Selecciona primero una o más capas tocándolas en el visor.")
    _renderer.set_water_transform_mode(None if mode == "none" else mode)
    labels = {"move": "Mover", "rotate": "Girar", "scale": "Escalar", "none": "Finalizado"}
    return labels[mode] + (" · arrastra un eje del gizmo." if mode != "none" else ".")


def water_transform_selected(mode: str, x: float, y: float, z: float) -> str:
    """Transforma las superficies seleccionadas en coordenadas de vista y las escribe en MDL3."""
    import math
    import numpy as np
    from app.core import geometry
    from app.viewer3d import scene
    agua, model, _data = _water_require()
    if mode not in ("move", "rotate", "scale"):
        raise ValueError("Tipo de transformación de Agua/Lava desconocido.")
    indices = sorted(getattr(_renderer, "water_selected", set()) if _renderer is not None else ())
    groups = agua.mallas(model)
    indices = [i for i in indices if 0 <= i < len(groups)]
    if not indices:
        raise RuntimeError("Selecciona primero una o más capas de Agua/Lava.")
    surface_ids = sorted({
        int(surface_id)
        for group_index in indices
        for surface_id in groups[group_index].get("superficies", [])
    })
    surfaces = [model.superficies[i] for i in surface_ids if 0 <= i < len(model.superficies)]
    if not surfaces:
        raise RuntimeError("La selección no contiene superficies editables.")
    values = tuple(float(v) for v in (x, y, z))
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Los valores de transformación deben ser finitos.")
    view_sets = [
        scene.conv_array(agua.vertices(model, surface)[:, :3].astype(np.float64))
        for surface in surfaces
    ]
    points = np.concatenate(view_sets, axis=0)
    pivot = (points.min(axis=0) + points.max(axis=0)) * 0.5
    if mode == "move":
        matrix = geometry.matrix("move", values, pivot)
        label = "Desplazamiento"
    elif mode == "scale":
        if any(v < 0.001 or v > 100.0 for v in values):
            raise ValueError("La escala debe estar entre 0.001 y 100 en cada eje.")
        matrix = geometry.matrix("scale", values, pivot)
        label = "Escala"
    else:
        axes = [i for i, angle in enumerate(values) if abs(angle) > 1e-9]
        if len(axes) != 1:
            raise ValueError("La rotación del gizmo debe especificar un solo eje.")
        matrix = geometry.matrix("rotate", (values[axes[0]], axes[0]), pivot)
        label = "Rotación"
    transformed = [geometry.apply_view(view, matrix) for view in view_sets]
    if any(not np.isfinite(array).all() or
           np.any(np.abs(array) > np.finfo(np.float32).max)
           for array in transformed):
        raise ValueError("La transformación supera el rango float32 del MDL3.")
    before = bytes(_container.entries[_WATER_ENTRY].data)
    for surface, view in zip(surfaces, transformed):
        game = np.empty_like(view, dtype=np.float64)
        game[:, 0] = view[:, 0]
        game[:, 1] = -view[:, 2]
        game[:, 2] = view[:, 1]
        vertices = agua.vertices(model, surface)
        vertices[:, :3] = game.astype(np.float32)
        agua.set_vertices(model, surface, vertices)
    updated = agua.build(model)
    if updated == before:
        return "La transformación no produjo cambios."
    _water_undo_stack.append(before)
    del _water_undo_stack[:-30]
    _container.set_entry(_WATER_ENTRY, updated)
    _sync_water_renderer()
    if _renderer is not None and hasattr(_renderer, "set_water_transform_mode"):
        _renderer.set_water_transform_mode(mode)
    return f"{label} aplicada a {len(indices)} capa(s) de Agua/Lava."


def water_gizmo_transform(start_x: float, start_y: float,
                          end_x: float, end_y: float) -> str:
    if _renderer is None or not getattr(_renderer, "water_transform_active", False):
        raise RuntimeError("Activa Mover, Girar o Escalar antes de arrastrar.")
    axis = _renderer.gizmo_hit_test(float(start_x), float(start_y))
    if axis is None:
        raise RuntimeError("Arrastra una de las flechas roja, verde o azul del gizmo.")
    values = _renderer.gizmo_drag_values(
        axis, (float(start_x), float(start_y)), (float(end_x), float(end_y))
    )
    mode = _renderer.transform_mode
    if mode == "rotate":
        return water_transform_selected(mode, *values)
    return water_transform_selected(mode, *values)


def water_undo_transform() -> str:
    """Deshace el último cambio persistido de capas Agua/Lava (propiedades, borrado o transformación)."""
    if not _water_undo_stack:
        raise RuntimeError("No hay cambios de Agua/Lava para deshacer.")
    if _format != "BT3" or _container is None:
        raise RuntimeError("No hay un mapa BT3 abierto para restaurar Agua/Lava.")
    entries = getattr(_container, "entries", [])
    if len(entries) <= _WATER_ENTRY:
        raise RuntimeError("El paquete ya no contiene la entrada MDL3 de Agua/Lava.")
    previous = _water_undo_stack.pop()
    _container.set_entry(_WATER_ENTRY, previous)
    _sync_water_renderer()
    if _renderer is not None:
        if hasattr(_renderer, "set_water_selection"):
            _renderer.set_water_selection(set())
        if hasattr(_renderer, "set_water_transform_mode"):
            _renderer.set_water_transform_mode(None)
    return "Último cambio de Agua/Lava deshecho; acción deshecha."


def water_set_color(kind: str, payload: str) -> str:
    """Actualiza los tintes MAPD BT3 con el mismo codec que usa el editor de PC."""
    import json
    from app.core import mapd
    if kind not in ("superficie", "relieve"):
        raise ValueError("El canal de color debe ser superficie o relieve.")
    index, data = _water_mapd_entry()
    if index is None or data is None:
        raise RuntimeError("Este mapa no contiene el bloque MAPD de color de Agua/Lava.")
    rgba = json.loads(payload)
    if not isinstance(rgba, list) or len(rgba) != 4:
        raise ValueError("El color requiere cuatro componentes RGBA.")
    if any(not 0 <= int(v) <= 255 for v in rgba):
        raise ValueError("Los valores RGBA deben estar entre 0 y 255.")
    updated = mapd.set_luz_agua(data, **{kind: tuple(int(v) for v in rgba)})
    _container.set_entry(index, updated)
    _sync_water_renderer()
    return water_editor_payload()

def water_delete_group(group_index: int) -> str:
    """Elimina una capa seleccionada y recompone tablas/texturas con el codec PC."""
    agua, model, _data = _water_require()
    groups = agua.mallas(model)
    index = int(group_index)
    if not 0 <= index < len(groups):
        raise IndexError("La capa de Agua/Lava seleccionada ya no existe.")
    remove = set(int(v) for v in groups[index].get("superficies", []))
    textures, surfaces = agua.desmontar(model)
    remaining = [item for sid, item in enumerate(surfaces) if sid not in remove]
    if remaining:
        used = sorted({int(item["tex"]) for item in remaining})
        remap = {old: new for new, old in enumerate(used)}
        for item in remaining:
            item["tex"] = remap[int(item["tex"])]
        updated = agua.construir([textures[i] for i in used], remaining)
    else:
        updated = b""
    before = bytes(_container.entries[_WATER_ENTRY].data)
    if updated != before:
        _water_undo_stack.append(before)
        del _water_undo_stack[:-30]
    _container.set_entry(_WATER_ENTRY, updated)
    if _renderer is not None and hasattr(_renderer, "set_water_selection"):
        _renderer.set_water_selection(set())
    _sync_water_renderer()
    if not updated:
        return "Se eliminó la última capa de Agua/Lava."
    return water_editor_payload()


def clear_collision() -> str:
    """Aplica la operación «Borrar colisión del mapa» del editor de PC."""
    global _model, _collision_brushes, _collision_selected, _collision_selected_indices, _collision_edit_mode, _collision_target_ex, _collision_target_flag, _collision_backup, _collision_backup_removed_surfaces, _collision_removed_surfaces
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa.")
    if _format == "BT3":
        from app.core.BT3 import collision_BT3
        edited = collision_BT3.clear(_model)
    elif _format == "TTT":
        from app.core import collision
        edited = collision.clear(_model.data)
    else:
        raise ValueError("Formato de mapa desconocido.")

    # Validar el resultado completo antes de mutar el contenedor del mapa.
    # Esta operación solo elimina las referencias SP2 que elimina el editor
    # original. No compacta ni reconstruye la geometría visual del mapa.
    parsed = _parse_map(edited, _format)
    from app.viewer3d import scene
    built = scene.build(parsed)
    if not built.draws:
        raise ValueError("La operación dejó el mapa sin geometría visible.")
    _container.set_entry(_entry_index, edited)
    _model = parsed
    _collision_brushes = []
    _collision_selected = -1
    _collision_selected_indices = set()
    _collision_edit_mode = False
    _collision_target_ex = None
    _collision_target_flag = 0
    _collision_backup = None
    _collision_backup_removed_surfaces = None
    _collision_removed_surfaces.clear()
    _renderer.collision_brush_lines = None
    _renderer.selected_collision_brush_lines = None
    camera_target = (
        _renderer.camera.target.copy()
        if _renderer is not None and hasattr(_renderer.camera.target, "copy")
        else None
    )
    camera_distance = (
        _renderer.camera.distance if _renderer is not None else None
    )
    if _renderer is not None:
        _renderer.set_scene(built)
        if camera_target is not None:
            _renderer.camera.target = camera_target
        if camera_distance is not None:
            _renderer.camera.distance = camera_distance
        if _renderer.initialized:
            _renderer._upload_lines()
    return "Colisión del mapa eliminada. Exporta el mapa para guardar el cambio."


# Estado del editor de colisiones Android. Se usan las mismas clases Brush
# y generadores geométricos que utiliza CollisionTab en la versión de PC.
_collision_brushes = []
_collision_selected = -1
_collision_selected_indices = set()
_collision_edit_mode = False
_collision_target_ex = None
_collision_target_flag = 0
_collision_backup = None
_collision_backup_removed_surfaces = None
_collision_removed_surfaces = set()
_collision_undo_stack = []
_collision_undo_tag = None
_collision_undo_time = 0.0


def _collision_snapshot(tag, coalesce=True, include_map=False):
    import time
    global _collision_undo_tag, _collision_undo_time
    now = time.monotonic()
    if coalesce and _collision_undo_tag == tag and now - _collision_undo_time < 1.0:
        _collision_undo_time = now
        return
    state = {"brushes": _clone_collision_brushes(_collision_brushes), "removed": set(_collision_removed_surfaces), "selected": _collision_selected, "indices": set(_collision_selected_indices), "edit_mode": _collision_edit_mode}
    if include_map and _model is not None:
        state["map_data"] = bytes(_model.data)
        state["map_snapshot"] = True
        state["backup"] = _clone_collision_brushes(_collision_backup) if _collision_backup is not None else None
        state["backup_removed"] = set(_collision_backup_removed_surfaces or ())
    _collision_undo_stack.append(state)
    del _collision_undo_stack[:-30]
    _collision_undo_tag, _collision_undo_time = tag, now


def undo_collision_edit():
    global _collision_brushes, _collision_removed_surfaces, _collision_selected
    global _collision_selected_indices, _collision_undo_tag, _collision_edit_mode
    global _collision_backup, _collision_backup_removed_surfaces
    if not _collision_edit_mode and (not _collision_undo_stack or not _collision_undo_stack[-1].get("map_snapshot")):
        raise RuntimeError("Entra primero en modo edición de colisiones.")
    if not _collision_undo_stack:
        raise RuntimeError("No hay cambios de colisión para deshacer.")
    state = _collision_undo_stack[-1]
    if state.get("map_snapshot"):
        if _container is None or _entry_index is None:
            raise RuntimeError("No se puede restaurar el mapa: falta el contenedor original.")
        parsed = _parse_map(state["map_data"], _format)
        built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
        if not built.draws:
            raise ValueError("El estado anterior no contiene geometría visible.")
        camera = getattr(_renderer, "camera", None) if _renderer is not None else None
        camera_target = camera.target.copy() if camera is not None and camera.target is not None else None
        camera_distance = camera.distance if camera is not None else None
        _container.set_entry(_entry_index, state["map_data"])
        globals()["_model"] = parsed
        if _renderer is not None:
            _renderer.set_scene(built)
            if camera_target is not None and getattr(_renderer, "camera", None) is not None:
                _renderer.camera.target, _renderer.camera.distance = camera_target, camera_distance
    _collision_undo_stack.pop()
    _collision_brushes = _clone_collision_brushes(state["brushes"])
    _collision_removed_surfaces = set(state["removed"])
    _collision_selected = min(state["selected"], len(_collision_brushes) - 1)
    _collision_selected_indices = {i for i in state["indices"] if 0 <= i < len(_collision_brushes)}
    if not _collision_selected_indices and _collision_selected >= 0:
        _collision_selected_indices = {_collision_selected}
    _collision_edit_mode = bool(state.get("edit_mode", _collision_edit_mode))
    if state.get("map_snapshot"):
        _collision_backup = _clone_collision_brushes(state["backup"]) if state.get("backup") is not None else None
        _collision_backup_removed_surfaces = set(state.get("backup_removed", ())) if _collision_edit_mode else None
        _load_collision_brushes(_model, _format) if not _collision_edit_mode else None
    _collision_undo_tag = None
    _collision_refresh_overlay()
    return f"Cambio deshecho · {len(_collision_brushes)} piezas"


def _load_collision_brushes(model, fmt):
    """Carga la colisión SP2 existente como mallas editables, igual que PC."""
    import numpy as np
    from app.core import brushes, collision
    from app.viewer3d.scene import conv
    _collision_brushes.clear()
    _collision_selected_indices.clear()
    _collision_removed_surfaces.clear()
    source = collision.existing_by_flag(model) if getattr(model, "sp2", None) else {}
    for surface, triangles in sorted(source.items()):
        converted = [
            tuple(conv(*vertex) for vertex in triangle)
            for triangle in triangles
        ]
        local, origin = brushes.centered(converted)
        brush = brushes.Brush(
            brushes.MESH, f"Colisión del mapa · {int(surface):#04x}",
            origin, [1.0, 1.0, 1.0], tris=local, surface=int(surface),
        )
        brush.user = False
        brush.dirty = False
        brush.firma = brushes.firma_de(brush.tris)
        _collision_brushes.append(brush)


def _collision_refresh_overlay():
    if _renderer is None:
        return
    if not _collision_edit_mode:
        _renderer.collision_brush_lines = None
        _renderer.selected_collision_brush_lines = None
        if _renderer.initialized:
            _renderer._upload_lines()
        return
    from app.core import brushes
    from app.viewer3d.scene import conv_array
    normal, selected = [], []
    selected_indices = _collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set())
    for index, brush in enumerate(_collision_brushes):
        if not brush.visible:
            continue
        lines = brushes.wire_segments(brush)
        if lines is None or not len(lines):
            continue
        target = selected if index in selected_indices else normal
        target.append(conv_array(lines))
    _renderer.collision_brush_lines = (
        __import__("numpy").concatenate(normal).astype("float32")
        if normal else None
    )
    _renderer.selected_collision_brush_lines = (
        __import__("numpy").concatenate(selected).astype("float32")
        if selected else None
    )
    if _renderer.initialized:
        _renderer._upload_lines()


def collision_edit_status():
    if _model is None:
        return "Abre un mapa antes de editar colisiones."
    return (f"Modo colisiones {'activo' if _collision_edit_mode else 'inactivo'} · "
            f"{len(_collision_brushes)} piezas · "
            f"selección {_collision_selected + 1 if _collision_selected >= 0 else 'ninguna'}")


def _clone_collision_brushes(source):
    import numpy as np
    from app.core import brushes
    cloned = []
    for item in source:
        copy = brushes.Brush(item.kind, item.name, list(item.pos), list(item.size),
            list(item.rot), None if item.tris is None else np.array(item.tris, copy=True),
            item.surface)
        copy.visible = item.visible
        copy.user = getattr(item, "user", True)
        copy.dirty = getattr(item, "dirty", False)
        cloned.append(copy)
    return cloned


def toggle_collision_edit():
    global _collision_edit_mode, _collision_backup, _collision_backup_removed_surfaces, _collision_undo_tag
    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    if not _collision_edit_mode and _collision_backup is None:
        _collision_backup = _clone_collision_brushes(_collision_brushes)
        _collision_backup_removed_surfaces = set(_collision_removed_surfaces)
    if not _collision_edit_mode:
        _collision_undo_stack.clear()
        _collision_undo_tag = None
    _collision_edit_mode = not _collision_edit_mode
    _collision_refresh_overlay()
    return collision_edit_status()


def cancel_collision_edit():
    global _collision_edit_mode, _collision_selected, _collision_selected_indices, _collision_brushes, _collision_backup, _collision_backup_removed_surfaces, _collision_removed_surfaces
    if not _collision_edit_mode:
        raise RuntimeError("El modo de edición de colisiones no está activo.")
    if _collision_backup is not None:
        _collision_brushes = _clone_collision_brushes(_collision_backup)
    _collision_backup = None
    if _collision_backup_removed_surfaces is not None:
        _collision_removed_surfaces = set(_collision_backup_removed_surfaces)
    _collision_backup_removed_surfaces = None
    _collision_selected = min(_collision_selected, len(_collision_brushes) - 1)
    _collision_selected_indices = {_collision_selected} if _collision_selected >= 0 else set()
    _collision_edit_mode = False
    _collision_refresh_overlay()
    return "Cambios de colisión descartados; se restauró el estado anterior."


def add_collision_brush(kind: str):
    global _collision_selected, _collision_selected_indices
    from app.core import brushes
    allowed = {
        "cubo": brushes.BOX, "rampa": brushes.RAMP,
        "plano": brushes.PLANE, "plano circular": brushes.DISC,
        "esfera": brushes.SPHERE, "domo": brushes.DOME,
        "capsula": brushes.CAPSULE, "cilindro": brushes.CYLINDER,
    }
    if not _collision_edit_mode:
        raise RuntimeError("Entra primero en modo edición de colisiones.")
    if kind not in allowed:
        raise ValueError("Forma de colisión no disponible en el editor original.")
    center = [0.0, 0.0, 0.0]
    if _renderer is not None and _renderer.scene is not None:
        center = _renderer.camera.target.astype(float).tolist()
    _collision_snapshot("añadir")
    brush = brushes.make(allowed[kind], center, 100.0, 4000.0)
    brush.user = True
    brush.dirty = True
    brush.name = f"{brushes.LABELS[allowed[kind]]} {len(_collision_brushes) + 1}"
    _collision_brushes.append(brush)
    _collision_selected = len(_collision_brushes) - 1
    _collision_selected_indices = {_collision_selected}
    _collision_refresh_overlay()
    return f"Pieza añadida: {brush.name}"


def select_collision_brush(index: int):
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode:
        raise RuntimeError("El modo de edición de colisiones no está activo.")
    if not 0 <= int(index) < len(_collision_brushes):
        raise IndexError("Pieza de colisión fuera de rango.")
    _collision_selected = int(index)
    _collision_selected_indices = {_collision_selected}
    _collision_refresh_overlay()
    brush = _collision_brushes[_collision_selected]
    return (f"{_collision_selected + 1}. {brush.name} · "
            f"superficie {brush.surface:#04x} · "
            f"posición {tuple(round(v, 1) for v in brush.pos)}")


def collision_brush_list():
    return [{"index": i, "name": b.name, "kind": b.kind,
             "visible": bool(b.visible), "surface": int(b.surface)}
            for i, b in enumerate(_collision_brushes)]


def collision_destructible_count():
    return len(getattr(_model, "ex", [])) if _model is not None else 0


def collision_destructible_label(index):
    if not 0 <= int(index) < collision_destructible_count(): raise IndexError("Destructible fuera de rango.")
    return f"Destructible {int(index)}"


def select_collision_destructible_target(ex_index, flag=0):
    global _collision_target_ex, _collision_target_flag, _collision_brushes, _collision_selected, _collision_selected_indices, _collision_backup, _collision_backup_removed_surfaces, _collision_removed_surfaces
    if _model is None: raise RuntimeError("Primero abre un mapa.")
    ex_index, flag = int(ex_index), int(flag)
    if not 0 <= ex_index < collision_destructible_count(): raise IndexError("Destructible fuera de rango.")
    if flag not in (0, 1): raise ValueError("El estado debe ser 0 (en pie) o 1 (roto).")
    if _collision_edit_mode: raise RuntimeError("Termina la edición actual antes de cambiar de destructible.")
    import numpy as np
    from app.core import brushes
    from app.viewer3d.scene import conv
    _collision_target_ex, _collision_target_flag = ex_index, flag
    _collision_backup = None
    _collision_backup_removed_surfaces = None
    _collision_removed_surfaces.clear()
    _collision_brushes = []
    _collision_selected_indices = set()
    grouped = {}
    for zone in getattr(_model, "sp2", []):
        for sub in getattr(zone, "submeshes", []):
            if int(sub.ex_ref) != ex_index or int(sub.flag) != flag or sub.mesh is None: continue
            for face in sub.mesh.faces:
                surface = int(face.flag) & 255
                tri = tuple(conv(*sub.mesh.vertices[i]) for i in face.idx)
                grouped.setdefault(surface, []).append(tri)
    for surface, triangles in sorted(grouped.items()):
        local, origin = brushes.centered(triangles)
        brush = brushes.Brush(brushes.MESH, f"Colisión destructible · {surface:#04x}", origin,
                              [1.0, 1.0, 1.0], tris=np.asarray(local, dtype=np.float32), surface=surface)
        brush.user = False
        brush.dirty = False
        _collision_brushes.append(brush)
    _collision_selected = 0 if _collision_brushes else -1
    _collision_selected_indices = {_collision_selected} if _collision_selected >= 0 else set()
    _collision_refresh_overlay()
    state = "en pie" if flag == 0 else "roto"
    return f"Destructible {ex_index} · estado {state} · {len(_collision_brushes)} grupos de superficie cargados"


def clear_destructible_collision():
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa.")
    if _collision_target_ex is None: raise RuntimeError("Selecciona primero un destructible y su estado.")
    from app.core import collision
    if _format == "BT3":
        from app.core.BT3 import collision_BT3 as codec
    else:
        codec = collision
    edited, removed = codec.remove_submeshes(_model.data, _model, _collision_target_ex, _collision_target_flag)
    if not removed: return "Ese estado del destructible no tenía colisión."
    parsed = _parse_map(edited, _format)
    built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
    if not built.draws: raise ValueError("El mapa resultante no contiene geometría visible.")
    _collision_snapshot("limpiar-colision-destructible", coalesce=False, include_map=True)
    _container.set_entry(_entry_index, edited)
    _model = parsed
    target, distance = _renderer.camera.target.copy(), _renderer.camera.distance
    _renderer.set_scene(built)
    _renderer.camera.target, _renderer.camera.distance = target, distance
    select_collision_destructible_target(_collision_target_ex, _collision_target_flag)
    return f"Colisión del destructible eliminada · {removed} submallas"


def _apply_destructible_collision_brushes(settings):
    global _model, _collision_edit_mode, _collision_selected, _collision_backup, _collision_backup_removed_surfaces
    import numpy as np
    from app.core import collision
    ex_index, state_flag = _collision_target_ex, _collision_target_flag
    if ex_index is None: raise RuntimeError("No hay un destino de destructible seleccionado.")
    if _format == "BT3":
        from app.core.BT3 import collision_BT3 as codec
    elif _format == "TTT":
        codec = collision
    else:
        raise ValueError("Formato de mapa desconocido.")
    dirty_surfaces = {int(b.surface) for b in _collision_brushes
                      if not getattr(b, "user", True) and getattr(b, "dirty", False)}
    skip_surfaces = dirty_surfaces | set(_collision_removed_surfaces)
    grouped = {}
    for brush in _collision_brushes:
        if brush.kind != "recorte" and (getattr(brush, "user", True) or getattr(brush, "dirty", False)):
            grouped.setdefault(int(brush.surface), []).extend(brush.triangles())
    old_grouped = {}
    old_reference_tris = []
    for zone in getattr(_model, "sp2", []):
        for sub in getattr(zone, "submeshes", []):
            if int(sub.ex_ref) != ex_index or int(sub.flag) != state_flag or sub.mesh is None: continue
            for face in sub.mesh.faces:
                surface = int(face.flag) & 255
                tri = tuple((float(sub.mesh.vertices[i][0]), float(sub.mesh.vertices[i][2]), -float(sub.mesh.vertices[i][1])) for i in face.idx)
                old_reference_tris.append(tri)
                if surface in skip_surfaces: continue
                old_grouped.setdefault(surface, []).append(tri)
    if settings["process_original"]:
        for surface, tris in old_grouped.items(): grouped.setdefault(surface, []).extend(tris)
    if not grouped and not old_grouped: raise RuntimeError("Añade una forma o carga una colisión antes de aplicar.")
    verts, faces, planes, flags = [], [], [], []
    prepared = []
    total_before = 0
    for surface, triangles in sorted(grouped.items()):
        game_tris = [tuple((float(v[0]), -float(v[2]), float(v[1])) for v in tri) for tri in triangles]
        tolerance = collision.tolerancia(game_tris)
        local_verts, local_faces = collision.weld(game_tris, tolerance)
        slope = None if float(settings["slope"]) >= 90 else float(settings["slope"])
        local_faces, local_planes = collision.filter_faces(local_verts, local_faces, slope, min_area=max(1e-6, tolerance*tolerance*0.5), orient=False)
        local_faces, local_planes = collision.simplify(local_verts, local_faces, local_planes, float(settings["detail"]), orient=False)
        if local_faces: prepared.append((surface, local_verts, local_faces, local_planes)); total_before += len(local_faces)
    generated_count = 0
    budget = int(settings["max_faces"]) or _collision_auto_face_budget()
    for surface, local_verts, local_faces, local_planes in prepared:
        if budget and total_before > budget and len(local_faces) > 4:
            target = max(4, int(round(budget * len(local_faces) / total_before)))
            if target < len(local_faces):
                local_verts, local_faces, _err = collision.decimar(local_verts, local_faces, objetivo=target, detalle=False)
                local_planes = [collision.plane_of(local_verts, face) for face in local_faces]
                valid = [(f, p) for f, p in zip(local_faces, local_planes) if p is not None]
                local_faces, local_planes = [x[0] for x in valid], [x[1] for x in valid]
        base = len(verts); verts.extend(local_verts)
        faces.extend(tuple(int(i)+base for i in face) for face in local_faces)
        planes.extend(local_planes)
        flags.extend(collision.flag_for(surface, plane, mark_walls=settings["walls"]) for plane in local_planes)
        generated_count += len(local_faces)
    if not settings["process_original"] and old_grouped:
        raw_verts, raw_faces, raw_planes, raw_flags = [], [], [], []
        for surface, triangles in sorted(old_grouped.items()):
            game_tris = [tuple((v[0], -v[2], v[1]) for v in tri) for tri in triangles]
            rv, rf = collision.weld(game_tris)
            rf, rp = collision.filter_faces(rv, rf, None, orient=False)
            base = len(raw_verts); raw_verts.extend(rv)
            raw_faces.extend(tuple(int(i)+base for i in face) for face in rf)
            raw_planes.extend(rp); raw_flags.extend(collision.flag_for(surface, plane, mark_walls=False) for plane in rp)
        base = len(verts); verts.extend(raw_verts)
        faces.extend(tuple(int(i)+base for i in face) for face in raw_faces)
        planes.extend(raw_planes); flags.extend(raw_flags)
    if not faces and _collision_removed_surfaces:
        edited, removed = codec.remove_submeshes(_model.data, _model, ex_index, state_flag)
        if not removed:
            raise ValueError("No se encontraron submallas de colisión para eliminar.")
        parsed = _parse_map(edited, _format)
        built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
        if not built.draws: raise ValueError("La eliminación dejó el mapa sin geometría visible.")
        _collision_snapshot("generar-colision-destructible", coalesce=False, include_map=True)
        _container.set_entry(_entry_index, edited)
        _model = parsed
        target, distance = _renderer.camera.target.copy(), _renderer.camera.distance
        _renderer.set_scene(built)
        _renderer.camera.target, _renderer.camera.distance = target, distance
        _collision_edit_mode, _collision_selected, _collision_selected_indices = False, -1, set()
        _collision_backup = None
        _collision_backup_removed_surfaces = None
        select_collision_destructible_target(ex_index, state_flag)
        return f"Colisión del destructible eliminada · {removed} submallas"
    if not faces: raise ValueError("No quedan caras válidas para la colisión del destructible.")
    if settings["flatten"] and generated_count: verts, _ = collision.flatten(verts, faces[:generated_count])
    if settings["height"] and generated_count: verts = collision.offset(verts, float(settings["height"]))
    if settings["compensate"] and generated_count and old_reference_tris:
        ref_game = [tuple((v[0], -v[2], v[1]) for v in tri) for tri in old_reference_tris]
        ref_verts, ref_faces = collision.weld(ref_game)
        sag = collision.sag(verts, faces[:generated_count], ref_verts, ref_faces,
                           limit=max(2.0, float(settings["detail"]) * 1.5))
        if sag > 0.5: verts = collision.offset(verts, -float(sag))
    data, _removed = codec.remove_submeshes(_model.data, _model, ex_index, state_flag)
    intermediate = _parse_map(data, _format)
    lo = tuple(min(float(verts[i][axis]) for face in faces for i in face) for axis in range(3))
    hi = tuple(max(float(verts[i][axis]) for face in faces for i in face) for axis in range(3))
    zones = collision.zones_for_box(intermediate, lo, hi)
    if not zones: raise ValueError("No hay celdas SP2 que cubran la colisión del destructible.")
    for zone_index in zones:
        zone = intermediate.sp2[zone_index]
        data = codec.write_submesh(data, zone, ex_index, state_flag, verts, faces, planes, flags)
    parsed = _parse_map(data, _format)
    built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
    if not built.draws: raise ValueError("El mapa resultante no contiene geometría visible.")
    _collision_snapshot("generar-colision-destructible", coalesce=False, include_map=True)
    _container.set_entry(_entry_index, data); _model = parsed
    target, distance = _renderer.camera.target.copy(), _renderer.camera.distance
    _renderer.set_scene(built); _renderer.camera.target, _renderer.camera.distance = target, distance
    _collision_edit_mode, _collision_selected, _collision_selected_indices = False, -1, set()
    _collision_backup = None
    _collision_backup_removed_surfaces = None
    select_collision_destructible_target(ex_index, state_flag)
    return f"Colisión destructible aplicada · {generated_count} caras nuevas · {len(zones)} celdas"

def collision_brush_visible(index):
    return bool(_collision_brushes[int(index)].visible)


def collision_set_brush_visibility(index, visible):
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    brush = _collision_brushes[int(index)]
    _collision_snapshot("visibilidad")
    brush.visible = bool(visible)
    _collision_refresh_overlay()
    return f"{brush.name}: {'visible' if brush.visible else 'oculta'}"


def collision_rename_brush(index, name):
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    name = str(name).strip()
    if not name or len(name) > 80: raise ValueError("El nombre debe tener entre 1 y 80 caracteres.")
    brush = _collision_brushes[int(index)]
    _collision_snapshot("renombrar")
    brush.name = name
    return f"Pieza renombrada: {name}"


def collision_brush_is_selected(index):
    selected = _collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set())
    return int(index) in selected


def select_all_collision_brushes():
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode:
        raise RuntimeError("El modo de edición de colisiones no está activo.")
    if not _collision_brushes:
        raise RuntimeError("No hay piezas de colisión.")
    _collision_selected_indices = set(range(len(_collision_brushes)))
    _collision_selected = 0
    _collision_refresh_overlay()
    return f"{len(_collision_selected_indices)} piezas de colisión seleccionadas."


def invert_collision_brush_selection():
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode:
        raise RuntimeError("El modo de edición de colisiones no está activo.")
    current = set(_collision_selected_indices) or (
        {_collision_selected} if 0 <= _collision_selected < len(_collision_brushes) else set()
    )
    _collision_selected_indices = set(range(len(_collision_brushes))) - current
    _collision_selected = min(_collision_selected_indices) if _collision_selected_indices else -1
    _collision_refresh_overlay()
    return f"Selección invertida: {len(_collision_selected_indices)} piezas."


def select_collision_brushes(indices):
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode: raise RuntimeError("El modo de edición de colisiones no está activo.")
    selected = sorted({int(i) for i in indices})
    if not selected or any(i < 0 or i >= len(_collision_brushes) for i in selected):
        raise IndexError("Selecciona una o varias piezas válidas.")
    _collision_selected_indices = set(selected)
    _collision_selected = selected[0]
    _collision_refresh_overlay()
    return f"{len(selected)} piezas de colisión seleccionadas"


def transform_collision_brushes(mode, x, y, z):
    selected = sorted(_collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set()))
    if not selected: raise RuntimeError("Selecciona una o varias piezas de colisión.")
    if len(selected) > 1 and any(_collision_brushes[i].kind == "recorte" for i in selected):
        raise RuntimeError("El recorte cilíndrico debe transformarse por separado.")
    if len(selected) == 1 and _collision_brushes[selected[0]].kind == "recorte":
        return transform_collision_brush(mode, x, y, z)
    values = [float(x), float(y), float(z)]
    if not all(__import__("math").isfinite(v) for v in values): raise ValueError("Transformación no finita.")
    _collision_snapshot("transformar")
    for index in selected:
        brush = _collision_brushes[index]
        if mode == "move": brush.pos = [brush.pos[i] + values[i] for i in range(3)]
        elif mode == "scale":
            if any(abs(v) < 1e-5 for v in values): raise ValueError("La escala no puede ser cero.")
            brush.size = [brush.size[i] * values[i] for i in range(3)]
        elif mode == "rotate": brush.rot = [brush.rot[i] + values[i] for i in range(3)]
        else: raise ValueError("Modo de transformación desconocido.")
        brush._clave = None; brush._hclave = None
        brush.dirty = True
    _collision_refresh_overlay()
    return f"{mode} aplicada a {len(selected)} piezas"

def collision_brush_count():
    return len(_collision_brushes)


def collision_brush_label(index: int):
    brush = _collision_brushes[int(index)]
    return f"{int(index) + 1}. {brush.name}"


def delete_collision_brush():
    return delete_collision_brushes()


def delete_collision_brushes():
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    selected = sorted(_collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set()))
    if not selected: raise RuntimeError("Selecciona una o varias piezas de colisión.")
    _collision_snapshot("eliminar")
    removed = [ _collision_brushes[i].name for i in selected ]
    for index in selected:
        brush = _collision_brushes[index]
        if not getattr(brush, "user", True): _collision_removed_surfaces.add(int(brush.surface))
    for index in reversed(selected): _collision_brushes.pop(index)
    _collision_selected = min(selected[0], len(_collision_brushes) - 1)
    _collision_selected_indices = {_collision_selected} if _collision_selected >= 0 else set()
    _collision_refresh_overlay()
    return f"{len(removed)} piezas eliminadas: {', '.join(removed)}"


def duplicate_collision_brush():
    return duplicate_collision_brushes()


def duplicate_collision_brushes():
    global _collision_selected, _collision_selected_indices
    import numpy as np
    from app.core import brushes
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    selected = sorted(_collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set()))
    if not selected: raise RuntimeError("Selecciona una o varias piezas de colisión.")
    _collision_snapshot("duplicar")
    clones = []
    for index in selected:
        src = _collision_brushes[index]
        clone = brushes.Brush(src.kind, f"{src.name} copia", list(src.pos), list(src.size),
            list(src.rot), None if src.tris is None else np.array(src.tris, copy=True), src.surface)
        clone.visible = src.visible
        clone.user = True
        clone.dirty = True
        _collision_brushes.append(clone)
        clones.append(len(_collision_brushes) - 1)
    _collision_selected_indices = set(clones)
    _collision_selected = clones[0]
    _collision_refresh_overlay()
    return f"{len(clones)} piezas duplicadas"


def transform_collision_brush(mode: str, x: float, y: float, z: float):
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        raise RuntimeError("Selecciona una pieza de colisión.")
    values = [float(x), float(y), float(z)]
    if not all(__import__("math").isfinite(v) for v in values):
        raise ValueError("La transformación contiene valores no finitos.")
    brush = _collision_brushes[_collision_selected]
    _collision_snapshot("transformar")
    if mode == "move":
        if brush.kind == "recorte":
            brush.pos = [brush.pos[0] + values[0], brush.pos[1] + values[1], brush.pos[2]]
        else:
            brush.pos = [brush.pos[i] + values[i] for i in range(3)]
    elif mode == "scale":
        if any(abs(v) < 1e-5 for v in values):
            raise ValueError("La escala no puede ser cero.")
        if brush.kind == "recorte":
            factor = (values[0] + values[1]) * 0.5
            brush.size = [brush.size[0] * factor, brush.size[1] * factor, brush.size[2]]
        else:
            brush.size = [brush.size[i] * values[i] for i in range(3)]
    elif mode == "rotate":
        if brush.kind == "recorte":
            raise ValueError("El recorte cilíndrico no admite rotación.")
        brush.rot = [brush.rot[i] + values[i] for i in range(3)]
    else:
        raise ValueError("Modo de transformación desconocido.")
    brush._clave = None
    brush._hclave = None
    brush.dirty = True
    _collision_refresh_overlay()
    return f"{mode} aplicada a {brush.name}"


def set_collision_surface(surface: int):
    from app.core import collision
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    allowed = {int(value) for value, _label in collision.SURFACES}
    if int(surface) not in allowed:
        raise ValueError("Tipo de superficie no reconocido por el editor original.")
    selected = sorted(_collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set()))
    if not selected: raise RuntimeError("Selecciona una o varias piezas de colisión.")
    _collision_snapshot("superficie")
    for index in selected:
        brush = _collision_brushes[index]
        if not getattr(brush, "user", True): _collision_removed_surfaces.add(int(brush.surface))
        brush.surface = int(surface)
        brush.dirty = True
    return f"Superficie actualizada: {int(surface):#04x} · aplicada a {len(selected)} piezas"


# --- Herramientas de visualización Android ---------------------------------

def reset_camera() -> str:
    if _renderer is None or _renderer.scene is None:
        return "Abre un mapa antes de centrar la cámara."
    import numpy as np
    _renderer.camera.target = np.asarray(_renderer.scene.center, dtype=np.float32)
    _renderer.camera.distance = max(float(_renderer.scene.radius) * 2.8, 1.0)
    _renderer.camera.yaw = -0.9
    _renderer.camera.pitch = 0.45
    return "Cámara centrada."


def toggle_grid() -> bool:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    _renderer.show_grid = not _renderer.show_grid
    if _renderer.initialized:
        _renderer._upload_lines()
    return _renderer.show_grid


def toggle_collision() -> bool:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    _renderer.show_collision = not _renderer.show_collision
    if _renderer.initialized:
        _renderer._upload_lines()
    return _renderer.show_collision


def toggle_textures() -> bool:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    _renderer.show_textures = not _renderer.show_textures
    return _renderer.show_textures


def toggle_vertex_colors() -> bool:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    _renderer.show_vertex_colors = not _renderer.show_vertex_colors
    return _renderer.show_vertex_colors


def toggle_projection() -> str:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    _renderer.camera.orthographic = not _renderer.camera.orthographic
    return "Ortográfica" if _renderer.camera.orthographic else "Perspectiva"


def toggle_culling() -> bool:
    if _renderer is None:
        raise RuntimeError("El visor no está preparado.")
    # A reflection changes triangle winding. The Android renderer currently
    # cannot mix front-face conventions per part, so keep culling disabled.
    if (not _renderer.backface_cull
            and getattr(_renderer, "reflection_winding_unsafe", False)):
        return False
    _renderer.backface_cull = not _renderer.backface_cull
    return _renderer.backface_cull


# --- Controles táctiles usados por MapGLSurfaceView -----------------------
def orbit_touch(dx: float, dy: float) -> None:
    if _renderer is not None:
        _renderer.orbit_touch(dx, dy)


def pan_touch(dx: float, dy: float) -> None:
    if _renderer is not None:
        _renderer.pan_touch(dx, dy)


def pinch_zoom(delta: float) -> None:
    if _renderer is not None:
        _renderer.pinch_zoom(delta)


# --- Controles visuales de transformación ----------------------------------
def set_transform_mode(mode: str) -> str:
    if _renderer is None or _renderer.scene is None:
        raise RuntimeError("Abre un mapa antes de editar.")
    if mode not in ("move", "rotate", "scale", "none"):
        raise ValueError("Modo de edición desconocido.")
    if mode != "none":
        if _model is None or not _model.parts:
            raise RuntimeError("Abre un mapa primero.")
        if not _selected_parts:
            _selected_parts.add(_selected_part)
            _sync_selection_visuals()
    _renderer.transform_mode = None if mode == "none" else mode
    if _renderer.initialized:
        _renderer._upload_lines()
    labels = {"move": "Mover", "rotate": "Girar", "scale": "Tamaño", "none": "Edición terminada"}
    return labels[mode] + (" · arrastra una flecha de color." if mode != "none" else ".")


def gizmo_transform(start_x: float, start_y: float, end_x: float, end_y: float) -> str:
    if _renderer is None or _renderer.transform_mode is None:
        return "Activa Mover, Girar o Tamaño antes de arrastrar."
    axis = _renderer.gizmo_hit_test(float(start_x), float(start_y))
    if axis is None:
        return "Toca una de las flechas roja, verde o azul para editar."
    values = _renderer.gizmo_drag_values(
        axis, (float(start_x), float(start_y)), (float(end_x), float(end_y))
    )
    names = ("X", "Y", "Z")
    mode = _renderer.transform_mode
    if mode == "move" and abs(values[axis]) < 1e-6:
        return "No hubo desplazamiento."
    if mode == "rotate" and abs(values[axis]) < 0.05:
        return "No hubo giro."
    if mode == "scale" and abs(values[axis] - 1.0) < 1e-4:
        return "No hubo cambio de tamaño."
    result = transform_selected(mode, *values)
    return result + f" · Eje {names[axis]}"


# --- Selección directa y gestión de partes ---------------------------------
def _sync_selection_visuals() -> None:
    if _renderer is None:
        return
    keys = set()
    if _model is not None:
        for index in _selected_parts:
            if 0 <= index < len(_model.parts):
                part = _model.parts[index]
                keys.add((part.group, part.index))
    _renderer.selected_part_keys = keys
    _renderer.selected_part_key = next(iter(keys)) if keys else None
    if _renderer.initialized:
        _renderer._upload_lines()


def select_at(x: float, y: float, mode: str = "select") -> str:
    global _selected_part
    if _renderer is None or _renderer.scene is None or _model is None:
        return "Abre un mapa antes de seleccionar una parte."
    from app.viewer3d import picking
    sc = _renderer.scene
    mvp = _renderer.camera.view_projection(_renderer.width, _renderer.height, sc.radius)
    hit = picking.pick(sc, sc.draws, mvp, float(x), float(y),
                       _renderer.width, _renderer.height)
    if hit is None:
        return "No se encontró geometría en ese punto."
    draw = hit[0]
    key = (draw.part.group, draw.part.index)
    index = next((i for i, part in enumerate(_model.parts)
                  if (part.group, part.index) == key), None)
    if index is None:
        return "La geometría tocada no corresponde a una parte editable."
    if mode == "deselect":
        if index in _selected_parts:
            _selected_parts.remove(index)
            _selected_part = next(iter(_selected_parts), 0)
            _sync_selection_visuals()
            return f"Parte {key[0]}:{key[1]} quitada · {len(_selected_parts)} seleccionadas."
        return "Esa parte no estaba seleccionada."
    if mode != "select":
        return "Modo táctil desconocido."
    _selected_parts.add(index)
    _selected_part = index
    _sync_selection_visuals()
    return f"Parte {key[0]}:{key[1]} añadida · {len(_selected_parts)} seleccionadas."


def clear_selection() -> str:
    global _selected_part, _selected_parts
    _selected_parts.clear()
    _selected_part = 0
    _sync_selection_visuals()
    return "Selección vaciada."


def selected_part_count() -> int:
    return len(_selected_parts)


def toggle_selected_visibility() -> str:
    if _renderer is None or _model is None or not _selected_parts:
        return "Selecciona una o más partes primero."
    keys = {( _model.parts[i].group, _model.parts[i].index ) for i in _selected_parts if 0 <= i < len(_model.parts)}
    hide = not all(key in _renderer.hidden_parts for key in keys)
    if hide:
        _renderer.hidden_parts.update(keys)
    else:
        _renderer.hidden_parts.difference_update(keys)
    if _renderer.initialized:
        _renderer._upload_lines()
    return f"{len(keys)} partes {'ocultas' if hide else 'visibles'}."


def focus_selected() -> str:
    if _renderer is None or _renderer.scene is None or _model is None or not _selected_parts:
        return "Selecciona una parte primero."
    keys = {( _model.parts[i].group, _model.parts[i].index ) for i in _selected_parts if 0 <= i < len(_model.parts)}
    draws = [item for item in _renderer.scene.draws if (item.part.group, item.part.index) in keys]
    if not draws:
        return "La selección no tiene geometría visible."
    import numpy as np
    if len(draws) == 1:
        _renderer.camera.target = np.asarray(draws[0].center, dtype=np.float32)
        _renderer.camera.distance = max(float(draws[0].radius) * 3.0, 1.0)
    else:
        low = np.min([np.asarray(item.center) - float(item.radius) for item in draws], axis=0)
        high = np.max([np.asarray(item.center) + float(item.radius) for item in draws], axis=0)
        _renderer.camera.target = ((low + high) * 0.5).astype(np.float32)
        _renderer.camera.distance = max(float(np.linalg.norm(high - low) * 0.5) * 3.0, 1.0)
    return f"Cámara enfocada en {len(draws)} partes."


# --- Edición geométrica real -----------------------------------------------

def _commit_geometry_edit(edited: bytes, select_ids=None, already_compacted: bool = False) -> None:
    global _model, _selected_part, _selected_parts
    selected_keys = set()
    if _model is not None:
        selected_keys = {
            (_model.parts[i].group, _model.parts[i].index)
            for i in _selected_parts if 0 <= i < len(_model.parts)
        }
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3, compactor3_BT3
        parsed = bma3_BT3.parse(edited, load_vertices=True)
        compacted = edited if already_compacted else compactor3_BT3.compact(parsed)
        _model = bma3_BT3.parse(compacted, load_vertices=True)
    else:
        from app.core import bma7, compactor
        parsed = bma7.parse(edited, load_vertices=True)
        compacted = edited if already_compacted else compactor.compact(parsed)
        _model = bma7.parse(compacted, load_vertices=True)
    _container.set_entry(_entry_index, compacted)
    if select_ids is not None:
        if _format == "BT3":
            _selected_parts = {
                i for i, part in enumerate(_model.parts)
                if ("BT3", part.group, part.gindex) in select_ids
            }
        else:
            _selected_parts = {
                i for i, part in enumerate(_model.parts)
                if ("TTT", part.group, part.index) in select_ids
            }
    else:
        _selected_parts = {
            i for i, part in enumerate(_model.parts)
            if (part.group, part.index) in selected_keys
        }
    if _selected_parts:
        _selected_part = min(_selected_parts)
    else:
        _selected_part = min(_selected_part, max(0, len(_model.parts) - 1))
    _build_scene()
    if _renderer is not None:
        _sync_selection_visuals()



def reduce_selected_geometry(percent: int = 50) -> str:
    """Adapta el reductor de malla original a las partes visuales seleccionadas."""
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    if _vertex_editor is not None:
        raise RuntimeError("Cierra el editor de vértices antes de reducir partes.")
    try:
        percent = int(percent)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("El porcentaje debe ser un entero entre 1 y 100.")
    if not 1 <= percent <= 100:
        raise ValueError("El porcentaje debe estar entre 1 y 100.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    indices = [i for i in indices if 0 <= i < len(_model.parts)]
    if not indices:
        raise RuntimeError("Selecciona una o varias partes visuales.")
    from app.core import malla
    changes = {}
    total_before = total_after = 0
    for index in indices:
        part = _model.parts[index]
        triangles = malla.leer_parte(_model, _format, part)
        if not triangles:
            continue
        total_before += len(triangles)
        target = max(4, len(triangles) * percent // 100)
        reduced = malla.reducir(triangles, target)
        if not reduced:
            raise ValueError(f"La reducción de la parte {index + 1} produjo una malla vacía.")
        changes[(part.group, part.index)] = reduced
        total_after += len(reduced)
    if not changes:
        raise RuntimeError("La selección no contiene triángulos visuales reducibles.")
    if total_after >= total_before:
        return f"Sin cambios · {len(changes)} partes · {total_before} triángulos."
    edited, already_compacted = _vertex_editor_build_map(changes)
    _commit_geometry_edit(edited, already_compacted=already_compacted)
    return (f"{len(changes)} partes visuales reducidas · "
            f"{total_before} → {total_after} triángulos.")


def import_visual_obj(path: str, scale: float = 1.0, axis: str = "Y") -> str:
    """Importa OBJ como geometría visual usando obj.leer y los writers malla originales."""
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    if _vertex_editor is not None:
        raise RuntimeError("Cierra el editor de vértices antes de importar geometría.")
    import math
    import os
    try:
        scale = float(scale)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("La escala debe ser un número válido.")
    if not math.isfinite(scale) or not 0.0001 <= scale <= 10000.0:
        raise ValueError("La escala debe estar entre 0.0001 y 10000.")
    axis = str(axis).upper()
    if axis not in ("Y", "Z"):
        raise ValueError("El eje vertical debe ser Y o Z.")
    path = str(path)
    if not path.lower().endswith(".obj") or not os.path.isfile(path):
        raise ValueError("Selecciona un archivo OBJ existente.")
    if not _model.textures:
        raise RuntimeError("El mapa necesita al menos una textura para insertar geometría visual.")
    from app.core import obj, malla
    parsed = obj.leer(path, scale, axis)
    pieces = obj.colocar(parsed["piezas"], [0.0, 0.0, 0.0])
    if not pieces:
        raise ValueError("El OBJ no contiene piezas importables.")
    selected_index = _selected_part if 0 <= _selected_part < len(_model.parts) else 0
    target_group = int(_model.parts[selected_index].group)
    texture = int(getattr(_model.parts[selected_index], "tex_index", 0))
    if not 0 <= texture < len(_model.textures):
        texture = 0
    color = malla.COLOR_BT3 if _format == "BT3" else malla.COLOR_TTT
    vertex_limit = malla.TOPE_VERTICES.get(_format, 1024)
    entries = []
    imported_triangles = 0
    for piece in pieces:
        triangles = piece.get("tris") or []
        if not triangles:
            continue
        imported_triangles += len(triangles)
        ordered = malla.ordenar_por_localidad(triangles)
        for chunk in malla.partir(ordered, vertex_limit):
            encoded = malla.desde_triangulos(chunk, color, usar_color=True)
            entries.append((encoded, texture))
    if not entries:
        raise ValueError("El OBJ no produjo triángulos válidos.")
    rebuilt, keys = malla.insertar_varias(_model, _format, entries, target_group)
    already_compacted = False
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3, compactor3_BT3
        compacted = compactor3_BT3.compact(bma3_BT3.parse(rebuilt, load_vertices=True))
        parsed_final = bma3_BT3.parse(compacted, load_vertices=True)
        key_set = {(int(group), int(index)) for group, index in keys}
        select_ids = {
            ("BT3", part.group, part.gindex) for part in parsed_final.parts
            if (part.group, part.index) in key_set
        }
        edited = compacted
        already_compacted = True
    elif _format == "TTT":
        from app.core import bma7, compactor
        parsed_rebuilt = bma7.parse(rebuilt, load_vertices=True)
        compacted = compactor.compact(parsed_rebuilt)
        parsed_final = bma7.parse(compacted, load_vertices=True)
        if compactor.verify(parsed_rebuilt, parsed_final):
            edited = compacted
            already_compacted = True
        else:
            edited = rebuilt
            parsed_final = parsed_rebuilt
        key_set = {(int(group), int(index)) for group, index in keys}
        select_ids = {
            ("TTT", part.group, part.index) for part in parsed_final.parts
            if (part.group, part.index) in key_set
        }
    else:
        raise ValueError("Formato de mapa desconocido.")
    if not select_ids:
        raise ValueError("La importación se generó, pero no se pudieron resolver las partes nuevas.")
    _commit_geometry_edit(edited, select_ids=select_ids,
                          already_compacted=already_compacted)
    return (f"OBJ visual importado · {len(select_ids)} partes · "
            f"{imported_triangles} triángulos · grupo {target_group + 1}. "
            "Se usó la textura activa como reserva; los materiales externos del MTL "
            "no se incorporan automáticamente en Android.")

def duplicate_selected() -> str:
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    parts = [_model.parts[i] for i in indices if 0 <= i < len(_model.parts)]
    if not parts:
        raise RuntimeError("Selecciona al menos una parte.")
    from app.core.duplicate import duplicate_parts
    edited, clone_ids = duplicate_parts(_model.data, _model, parts, _format)
    clone_ids = set(clone_ids)
    _commit_geometry_edit(edited, select_ids=clone_ids)
    if _renderer is not None:
        if _format == "BT3":
            clone_keys = {
                (part.group, part.index) for part in _model.parts
                if ("BT3", part.group, part.gindex) in clone_ids
            }
        else:
            clone_keys = {
                (part.group, part.index) for part in _model.parts
                if ("TTT", part.group, part.index) in clone_ids
            }
        _renderer.hidden_parts.difference_update(clone_keys)
        _sync_selection_visuals()
    return (
        f"{len(parts)} parte(s) duplicada(s) y seleccionada(s). "
        "La copia conserva su posición; usa Mover para separarla. "
        "La colisión no se duplica."
    )


def transform_selected(mode: str, x: float, y: float, z: float) -> str:
    if _model is None or not _model.parts:
        raise RuntimeError("Primero abre un mapa.")
    import math
    import numpy as np
    from app.core import geometry
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    parts = [_model.parts[i] for i in indices if 0 <= i < len(_model.parts)]
    if not parts:
        raise RuntimeError("Selecciona al menos una parte.")
    part = parts[0]
    values = tuple(float(v) for v in (x, y, z))
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Los valores deben ser números finitos.")
    point_sets = [geometry.part_view_points(item) for item in parts]
    point_sets = [points for points in point_sets if len(points)]
    if not point_sets:
        raise ValueError("La selección no contiene vértices.")
    points = np.concatenate(point_sets, axis=0)
    pivot = (points.min(axis=0) + points.max(axis=0)) * 0.5
    if mode == "move":
        mat = geometry.matrix("move", values, pivot)
        label = "Desplazamiento"
    elif mode == "scale":
        if any(abs(v) < 0.001 or abs(v) > 100.0 for v in values):
            raise ValueError("La escala debe estar entre 0.001 y 100 en cada eje.")
        mat = geometry.matrix("scale", values, pivot)
        label = "Escala"
    elif mode == "rotate":
        if any(abs(v) > 3600.0 for v in values):
            raise ValueError("La rotación máxima permitida es ±3600 grados.")
        mat = np.eye(4, dtype=np.float64)
        for axis, angle in enumerate(values):
            if abs(angle) > 1e-9:
                mat = geometry.matrix("rotate", (angle, axis), pivot) @ mat
        label = "Rotación"
    else:
        raise ValueError("Tipo de transformación desconocido.")
    if any(geometry.out_of_range(item, mat) for item in parts):
        raise ValueError("La transformación supera el rango de coordenadas que admite este formato.")
    edited, _ = geometry.transform_parts(_model.data, _model, parts, mat)
    _commit_geometry_edit(edited)
    return f"{label} aplicada a {len(parts)} partes seleccionadas. · {editor_status()}"


def isolate_selected() -> str:
    if _model is None or _renderer is None or not _selected_parts:
        return "Selecciona una o más partes primero."
    keep = {( _model.parts[i].group, _model.parts[i].index ) for i in _selected_parts if 0 <= i < len(_model.parts)}
    _renderer.hidden_parts = {(part.group, part.index) for part in _model.parts if (part.group, part.index) not in keep}
    if _renderer.initialized:
        _renderer._upload_lines()
    return f"{len(keep)} partes aisladas en el visor."


def show_all_parts() -> str:
    if _renderer is None:
        return "El visor no está preparado."
    _renderer.hidden_parts.clear()
    if _renderer.initialized:
        _renderer._upload_lines()
    return "Todas las partes están visibles."


# --- Iluminación de vértices (port del PaintTab / lightbake de escritorio) ---
_lighting_lights = []
_lighting_settings = None
_lighting_motor = None
_lighting_backup = None
_lighting_base_mask = None
_lighting_active = False
_lighting_include_sky = False
_lighting_excluded_parts = set()
_lighting_selected_light = -1


def _lighting_reset_progress():
    if _lighting_motor is None:
        return
    _lighting_motor.caches.clear()
    _lighting_motor.ao_suma[:] = 0
    _lighting_motor.ao_n = 0
    _lighting_motor.rebote_arr = None
    _lighting_motor._reb_clave = None


def _lighting_refresh_mask():
    """Mantiene la máscara de preview del motor: el cielo nunca recibe AO/sombras."""
    if _lighting_motor is None or _renderer is None or _renderer.scene is None:
        return
    if _lighting_base_mask is not None:
        _lighting_motor.mask[:] = _lighting_base_mask


def _lighting_bake_mask():
    """Replica el alcance de escritura del PaintTab: exclusiones y cielo son bake-only."""
    import numpy as np
    if _lighting_motor is None or _renderer is None or _renderer.scene is None:
        return np.zeros(0, dtype=bool)
    mask = _lighting_motor.mask.copy()
    for draw in getattr(_renderer.scene, "draws", ()):
        part = getattr(draw, "part", None)
        if part is None:
            continue
        key = (int(part.group), int(part.index))
        start = int(draw.vert_start)
        end = start + int(draw.vert_count)
        if int(part.group) == 0:
            mask[start:end] = bool(_lighting_include_sky) and key not in _lighting_excluded_parts
        elif key in _lighting_excluded_parts:
            mask[start:end] = False
    return mask

def _lighting_preview():
    if not _lighting_active or _lighting_motor is None or _renderer is None:
        return
    from app.core import lightbake
    import numpy as np
    preview = lightbake.a_colores(
        _lighting_motor.compuesto(_lighting_lights, _lighting_settings)
    )
    mask = _lighting_motor.mask
    if _lighting_backup is not None:
        _renderer.scene.vertices[:, 5:8] = _lighting_backup
    _renderer.scene.vertices[mask, 5:8] = preview[mask]
    _renderer.refresh_colors()


def lighting_preview_step():
    """Avanza una muestra de sombra/AO por frame para una previsualización progresiva."""
    if not _lighting_active or _lighting_motor is None:
        return ""
    from app.core import lightbake
    motor = _lighting_motor
    for light in _lighting_lights:
        if (not light.get("activa", True) or not light.get("sombra", True)
                or float(light.get("energia", 1.0)) <= 0):
            continue
        cached = motor.caches.get(motor.clave(light))
        samples = cached[1] if cached is not None else 0
        if samples < lightbake.SOMBRA_MUESTRAS:
            if not motor.muestra_sombra(light, lambda: False, _lighting_settings):
                return "Calculando sombras…"
            _lighting_preview()
            return f"Sombras: {samples + 1}/{lightbake.SOMBRA_MUESTRAS}"
    if _lighting_settings.get("oclusion", True) and motor.ao_n < lightbake.AO_MUESTRAS:
        if not motor.muestra_ao(lambda: False, _lighting_settings):
            return "Calculando oclusión ambiental…"
        _lighting_preview()
        return f"Oclusión ambiental: {motor.ao_n}/{lightbake.AO_MUESTRAS}"
    return "Vista previa de sombras y AO completa."


def lighting_enter() -> str:
    global _lighting_settings, _lighting_motor, _lighting_backup, _lighting_active
    global _lighting_base_mask
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("Abre un mapa antes de entrar en iluminación.")
    if _lighting_active:
        return "El modo de iluminación ya está activo."
    from app.core import lightbake, luces
    global _lighting_include_sky, _lighting_excluded_parts, _lighting_selected_light
    _lighting_settings = luces.ajustes_de(None)
    _lighting_motor = lightbake.Motor(_renderer.scene)
    _lighting_base_mask = _lighting_motor.mask.copy()
    _lighting_backup = _renderer.scene.vertices[:, 5:8].copy()
    _lighting_include_sky = False
    _lighting_excluded_parts = set()
    _lighting_selected_light = -1
    _lighting_refresh_mask()
    _lighting_active = True
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(None)
    _lighting_preview()
    return ("Modo ILUMINACIÓN activo · añade luces o aplica un ambiente. "
            "La vista previa no modifica el archivo hasta hornear.")


def lighting_light_count() -> int:
    return len(_lighting_lights)


def lighting_light_label(index: int) -> str:
    if not 0 <= int(index) < len(_lighting_lights):
        raise IndexError("Índice de luz fuera de rango.")
    light = _lighting_lights[int(index)]
    pos = ", ".join(f"{float(v):.1f}" for v in light["pos"])
    return f'{light["nombre"]} · {light["tipo"]} · ({pos})'


def lighting_add_light(kind: str, x=None, y=None, z=None,
                       red=255, green=244, blue=224, energy=100) -> str:
    global _lighting_selected_light
    if not _lighting_active or _renderer is None:
        raise RuntimeError("Activa primero el modo de iluminación.")
    from app.core import luces
    import math
    if kind not in {luces.PUNTO, luces.SOL, luces.FOCO, luces.AREA}:
        raise ValueError("Tipo de luz no disponible en el editor original.")
    channels = tuple(int(v) for v in (red, green, blue))
    energy = float(energy)
    if any(v < 0 or v > 255 for v in channels):
        raise ValueError("El color RGB debe estar entre 0 y 255.")
    if not math.isfinite(energy) or not 0 <= energy <= 600:
        raise ValueError("La energía debe estar entre 0 y 600 por ciento.")
    scene = _renderer.scene
    center = scene.focus_center if scene.focus_radius > 0 else scene.center
    radius = scene.focus_radius if scene.focus_radius > 0 else scene.radius * .4
    number = sum(1 for light in _lighting_lights if light["tipo"] == kind) + 1
    light = luces.nueva(kind, center, radius, number)
    if x is not None or y is not None or z is not None:
        coords = [float(v) for v in (x, y, z)]
        if not all(math.isfinite(v) and abs(v) <= 1.0e7 for v in coords):
            raise ValueError("La posición debe contener coordenadas finitas válidas.")
        light["pos"] = coords
    light["mira"] = [float(light["pos"][0]), float(light["pos"][1]),
                     float(light["pos"][2]) - max(float(radius) * .2, 1.0)]
    light["color"] = list(channels)
    light["energia"] = energy / 100.0
    _lighting_lights.append(light)
    _lighting_reset_progress()
    _lighting_selected_light = len(_lighting_lights) - 1
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(light["pos"])
    _lighting_preview()
    return f'{light["nombre"]} añadida · {len(_lighting_lights)} luces.'


def lighting_remove_light(index: int) -> str:
    if not _lighting_active:
        raise RuntimeError("Activa primero el modo de iluminación.")
    index = int(index)
    if not 0 <= index < len(_lighting_lights):
        raise IndexError("Índice de luz fuera de rango.")
    removed = _lighting_lights.pop(index)
    global _lighting_selected_light
    if _lighting_selected_light == index:
        _lighting_selected_light = -1
    elif _lighting_selected_light > index:
        _lighting_selected_light -= 1
    if _lighting_motor is not None:
        _lighting_reset_progress()
    if hasattr(_renderer, "set_lighting_gizmo"):
        selected = (_lighting_lights[_lighting_selected_light]["pos"]
                    if 0 <= _lighting_selected_light < len(_lighting_lights) else None)
        _renderer.set_lighting_gizmo(selected)
    _lighting_preview()
    return f'{removed["nombre"]} eliminada.'


def lighting_set_ambient(red: int, green: int, blue: int,
                         intensity: int = 100, exposure: int = 100,
                         smoothing: int = 50, ambient_occlusion: bool = True,
                         color_bounce: bool = True,
                         distant_shadows: bool = False) -> str:
    if not _lighting_active:
        raise RuntimeError("Activa primero el modo de iluminación.")
    values = tuple(int(v) for v in (red, green, blue, intensity, exposure, smoothing))
    if any(v < 0 or v > 255 for v in values[:3]):
        raise ValueError("El color ambiental debe estar entre 0 y 255.")
    if not 0 <= values[3] <= 300:
        raise ValueError("La intensidad ambiental debe estar entre 0 y 300 por ciento.")
    if not 20 <= values[4] <= 400:
        raise ValueError("La exposición debe estar entre 20 y 400 por ciento.")
    if not 0 <= values[5] <= 100:
        raise ValueError("El suavizado debe estar entre 0 y 100 por ciento.")
    _lighting_settings.update({
        "ambiente": list(values[:3]),
        "intensidad_ambiente": values[3] / 100.0,
        "exposicion": values[4] / 100.0,
        "suavizado": values[5] / 100.0,
        "oclusion": bool(ambient_occlusion),
        "rebote": bool(color_bounce),
        "sombra_lejana": bool(distant_shadows),
    })
    _lighting_reset_progress()
    _lighting_preview()
    return "Ambiente actualizado · la vista previa se ha recalculado."


def lighting_apply_preset(key: str) -> str:
    global _lighting_selected_light
    if not _lighting_active:
        raise RuntimeError("Activa primero el modo de iluminación.")
    from app.core import luces, lightbake
    scene = _renderer.scene
    center = scene.focus_center if scene.focus_radius > 0 else scene.center
    radius = scene.focus_radius if scene.focus_radius > 0 else scene.radius * .4
    previous_bias = _lighting_settings.get("sesgo", 1.0)
    distant_shadows = _lighting_settings.get("sombra_lejana", False)
    if key == "original":
        original = _lighting_backup
        settings, inferred = lightbake.ajustar_original(
            _lighting_motor, original, lambda: False
        )
        if settings is None:
            raise RuntimeError("No se pudo analizar la iluminación original.")
        _lighting_settings.clear()
        _lighting_settings.update(settings)
        _lighting_lights[:] = []
        for direction, color, energy in inferred:
            light = luces.nueva(luces.SOL, center, radius, len(_lighting_lights) + 1)
            light["nombre"] = "Sol del original"
            light["color"] = list(color)
            light["energia"] = float(energy)
            light["pos"] = [float(center[i] + direction[i] * radius * 1.4) for i in range(3)]
            light["mira"] = [float(v) for v in center]
            _lighting_lights.append(light)
    else:
        settings = luces.ajustes_de_preset(key)
        if settings is None:
            raise ValueError("Ambiente predefinido desconocido.")
        lights = luces.luces_de_preset(key, center, radius)
        _lighting_settings.clear()
        _lighting_settings.update(settings)
        _lighting_lights[:] = lights
    _lighting_settings["sesgo"] = previous_bias
    _lighting_settings["sombra_lejana"] = distant_shadows
    _lighting_selected_light = -1
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(None)
    _lighting_reset_progress()
    _lighting_preview()
    return (f'Ambiente "{luces.NOMBRES_PRESET.get(key, key)}" aplicado · '
            f'{len(_lighting_lights)} luces.')


def lighting_cancel() -> str:
    global _lighting_motor, _lighting_backup, _lighting_active, _lighting_settings
    global _lighting_base_mask
    if not _lighting_active:
        return "El modo de iluminación no está activo."
    if _renderer is not None and _renderer.scene is not None and _lighting_backup is not None:
        _renderer.scene.vertices[:, 5:8] = _lighting_backup
        _renderer.refresh_colors()
    _lighting_lights.clear()
    _lighting_motor = None
    _lighting_backup = None
    _lighting_base_mask = None
    _lighting_settings = None
    _lighting_active = False
    global _lighting_selected_light, _lighting_excluded_parts, _lighting_include_sky
    _lighting_selected_light = -1
    _lighting_excluded_parts = set()
    _lighting_include_sky = False
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(None)
    return "Vista previa descartada · el mapa no fue modificado."


def lighting_bake() -> str:
    global _lighting_motor, _lighting_backup, _lighting_active, _lighting_settings
    global _lighting_base_mask
    if not _lighting_active or _lighting_motor is None:
        raise RuntimeError("Activa primero el modo de iluminación.")
    if _model is None or _renderer is None or _renderer.scene is None:
        raise RuntimeError("No hay un mapa preparado.")
    from app.core import lightbake, vpaint, bma7
    import numpy as np
    latest = {"value": None}
    motor = _lighting_motor
    motor.trabajar(
        _lighting_lights, _lighting_settings,
        lambda result, message: latest.__setitem__("value", result),
        lambda: False,
        lightbake.SOMBRA_FINAL, lightbake.AO_FINAL,
    )
    composite = latest["value"]
    if composite is None:
        composite = motor.compuesto(_lighting_lights, _lighting_settings)
    bake_mask = _lighting_bake_mask()
    indices = np.nonzero(bake_mask)[0]
    if not len(indices):
        raise RuntimeError("No hay vértices aptos para hornear iluminación.")
    packed = lightbake.hornear(composite[indices])
    edits = vpaint.escribir(
        _renderer.scene, indices, packed.astype(np.float32) / 255.0
    )
    if _format == "BT3":
        from app.core.BT3 import bma3_BT3
        edited = bma3_BT3.set_vertex_colors(_model.data, edits)
    elif _format == "TTT":
        edited = bma7.set_vertex_colors(_model.data, edits)
    else:
        raise RuntimeError("Formato de mapa desconocido.")
    _commit_geometry_edit(edited)
    _lighting_motor = None
    _lighting_backup = None
    _lighting_base_mask = None
    _lighting_settings = None
    _lighting_active = False
    _lighting_lights.clear()
    global _lighting_selected_light, _lighting_excluded_parts, _lighting_include_sky
    _lighting_selected_light = -1
    _lighting_excluded_parts = set()
    _lighting_include_sky = False
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(None)
    return f"Iluminación horneada en {len(indices):,} vértices · {_format}."


def lighting_light_values(index: int) -> str:
    if not 0 <= int(index) < len(_lighting_lights):
        raise IndexError("Índice de luz fuera de rango.")
    light = _lighting_lights[int(index)]
    values = [
        *light["pos"], *light["color"], float(light.get("energia", 1.0)) * 100.0,
        float(light.get("alcance", 400.0)), float(light.get("radio", 8.0)),
        float(light.get("angulo", 45.0)), float(light.get("ancho", 120.0)),
        float(light.get("alto", 120.0)),
    ]
    return ",".join(str(value) for value in values) + "," + (
        "1" if light.get("sombra", True) else "0"
    )


def lighting_configure_light(index: int, x: float, y: float, z: float,
                              red: int, green: int, blue: int, energy: int,
                              reach: float, shadow_radius: float, angle: float,
                              width: float, height: float, casts_shadow: bool) -> str:
    if not _lighting_active:
        raise RuntimeError("Activa primero el modo de iluminación.")
    import math
    index = int(index)
    if not 0 <= index < len(_lighting_lights):
        raise IndexError("Índice de luz fuera de rango.")
    position = tuple(float(v) for v in (x, y, z))
    color = tuple(int(v) for v in (red, green, blue))
    numbers = (float(reach), float(shadow_radius), float(angle),
               float(width), float(height))
    if not all(math.isfinite(v) and abs(v) <= 1.0e7 for v in position):
        raise ValueError("La posición debe contener coordenadas finitas válidas.")
    if any(v < 0 or v > 255 for v in color):
        raise ValueError("El color RGB debe estar entre 0 y 255.")
    if not 5 <= int(energy) <= 600:
        raise ValueError("La energía debe estar entre 5 y 600 por ciento.")
    if not 10 <= numbers[0] <= 20000:
        raise ValueError("El alcance debe estar entre 10 y 20000.")
    if not 0 <= numbers[1] <= 400:
        raise ValueError("La suavidad de sombra debe estar entre 0 y 400.")
    if not 5 <= numbers[2] <= 120:
        raise ValueError("El ángulo debe estar entre 5 y 120 grados.")
    if not 5 <= numbers[3] <= 10000 or not 5 <= numbers[4] <= 10000:
        raise ValueError("El ancho y alto deben estar entre 5 y 10000.")
    light = _lighting_lights[index]
    old_pos = list(light["pos"])
    light["pos"] = list(position)
    # Mantiene la orientación relativa del foco/área al mover la luz.
    old_target = list(light["mira"])
    offset = [old_target[i] - old_pos[i] for i in range(3)]
    light["mira"] = [position[i] + offset[i] for i in range(3)]
    light["color"] = list(color)
    light["energia"] = int(energy) / 100.0
    light["alcance"] = numbers[0]
    light["radio"] = numbers[1]
    light["angulo"] = numbers[2]
    light["ancho"] = numbers[3]
    light["alto"] = numbers[4]
    light["sombra"] = bool(casts_shadow)
    _lighting_reset_progress()
    if _lighting_selected_light == index and hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(light["pos"])
    _lighting_preview()
    return f'{light["nombre"]} actualizada · posición ({position[0]:.1f}, {position[1]:.1f}, {position[2]:.1f}).'


def lighting_part_count() -> int:
    return len(_model.parts) if _model is not None else 0


def lighting_part_label(index: int) -> str:
    if _model is None or not 0 <= int(index) < len(_model.parts):
        raise IndexError("Parte fuera de rango.")
    part = _model.parts[int(index)]
    key = (int(part.group), int(part.index))
    names = getattr(_renderer.scene, "part_names", {}) if _renderer else {}
    return str(names.get(key, f"Grupo {part.group} · Parte {part.index}"))


def lighting_part_excluded(index: int) -> bool:
    if _model is None or not 0 <= int(index) < len(_model.parts):
        raise IndexError("Parte fuera de rango.")
    part = _model.parts[int(index)]
    return (int(part.group), int(part.index)) in _lighting_excluded_parts


def lighting_set_excluded_parts(indices) -> str:
    global _lighting_excluded_parts
    if not _lighting_active or _model is None:
        raise RuntimeError("Activa primero el modo de iluminación.")
    selected = set()
    for raw in indices:
        index = int(raw)
        if not 0 <= index < len(_model.parts):
            raise IndexError("Una parte excluida está fuera de rango.")
        part = _model.parts[index]
        selected.add((int(part.group), int(part.index)))
    _lighting_excluded_parts = selected
    return f"{len(selected)} partes excluidas del horneado."


def lighting_set_include_sky(enabled: bool) -> str:
    global _lighting_include_sky
    if not _lighting_active:
        raise RuntimeError("Activa primero el modo de iluminación.")
    _lighting_include_sky = bool(enabled)
    return ("El cielo se incluirá en el horneado."
            if _lighting_include_sky else "El cielo queda excluido del horneado.")


def lighting_get_include_sky() -> bool:
    return bool(_lighting_include_sky)


def lighting_select_light(index: int) -> str:
    global _lighting_selected_light
    if not _lighting_active or not 0 <= int(index) < len(_lighting_lights):
        raise IndexError("Luz fuera de rango o modo de iluminación inactivo.")
    _lighting_selected_light = int(index)
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(_lighting_lights[_lighting_selected_light]["pos"])
    return f'{_lighting_lights[_lighting_selected_light]["nombre"]} seleccionada para mover.'


def lighting_gizmo_hit_test(x: float, y: float) -> int:
    if not _lighting_active or _lighting_selected_light < 0:
        return -1
    return int(_renderer.lighting_gizmo_hit_test(float(x), float(y)))


def lighting_move_selected_light(axis: int, start_x: float, start_y: float,
                                 end_x: float, end_y: float) -> str:
    global _lighting_selected_light
    import numpy as np
    if not _lighting_active or not 0 <= _lighting_selected_light < len(_lighting_lights):
        raise RuntimeError("Selecciona una luz antes de moverla.")
    if int(axis) not in (0, 1, 2):
        raise ValueError("Selecciona un eje X, Y o Z del gizmo.")
    delta = _renderer.lighting_gizmo_drag_values(
        int(axis), (float(start_x), float(start_y)),
        (float(end_x), float(end_y))
    )
    light = _lighting_lights[_lighting_selected_light]
    position = [float(light["pos"][i]) + float(delta[i]) for i in range(3)]
    if not all(np.isfinite(v) and abs(v) <= 1.0e7 for v in position):
        raise ValueError("El desplazamiento supera el rango permitido.")
    offset = [float(light["mira"][i]) - float(light["pos"][i]) for i in range(3)]
    light["pos"] = position
    light["mira"] = [position[i] + offset[i] for i in range(3)]
    _lighting_reset_progress()
    if hasattr(_renderer, "set_lighting_gizmo"):
        _renderer.set_lighting_gizmo(position)
    _lighting_preview()
    return f'{light["nombre"]} movida · X {position[0]:.1f}, Y {position[1]:.1f}, Z {position[2]:.1f}.'


# --- Herramientas avanzadas de colisión (paridad con CollisionTab de PC) ----

def _collision_source_triangles(skip_alpha=True):
    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    if not _selected_parts:
        raise RuntimeError("Selecciona una o varias partes del mapa.")
    from app.core import malla
    from app.viewer3d.scene import conv
    indices = sorted(_selected_parts)
    alpha = getattr(_renderer.scene, "tex_alpha", []) if _renderer and _renderer.scene else []
    triangles = []
    skipped = 0
    for index in indices:
        if not 0 <= index < len(_model.parts):
            continue
        part = _model.parts[index]
        tex = int(getattr(part, "tex_index", -1))
        if skip_alpha and alpha and 0 <= tex < len(alpha) and alpha[tex]:
            skipped += 1
            continue
        raw = malla.leer_parte(_model, _format, part)
        for tri in raw:
            points = [conv(float(v[0]), float(v[1]), float(v[2])) for v in tri]
            if len(points) == 3:
                triangles.append(tuple(tuple(float(c) for c in p) for p in points))
    if not triangles:
        raise RuntimeError("La selección no contiene triángulos sólidos utilizables.")
    return triangles, skipped


def capture_selected_collision(slope=None, detail=None):
    global _collision_selected
    if not _collision_edit_mode:
        raise RuntimeError("Entra primero en modo edición de colisiones.")
    import numpy as np
    from app.core import collision, brushes
    from app.viewer3d.scene import conv
    settings = collision_bake_settings()
    slope = settings["slope"] if slope is None else float(slope)
    detail = settings["detail"] if detail is None else float(detail)
    if not 0.0 <= slope <= 90.0 or not 0.0 <= detail <= 45.0:
        raise ValueError("Pendiente o simplificación fuera de rango.")
    source, skipped = _collision_source_triangles(skip_alpha=settings["skip_alpha"])
    game = [tuple((v[0], -v[2], v[1]) for v in tri) for tri in source]
    verts, faces = collision.weld(game)
    faces, planes = collision.filter_faces(verts, faces, None if slope >= 90 else slope)
    if not faces:
        raise ValueError("Ninguna cara supera el filtro de pendiente.")
    faces, planes = collision.simplify(verts, faces, planes, detail, orient=False)
    result = [tuple(conv(*verts[i]) for i in face) for face in faces]
    if not result:
        raise ValueError("La simplificación no produjo caras válidas.")
    brush = brushes.Brush(brushes.MESH, f"Malla capturada {len(_collision_brushes) + 1}",
        [0.0, 0.0, 0.0], [1.0, 1.0, 1.0], tris=np.asarray(result, dtype=np.float32))
    local, origin = brushes.centered(result)
    brush.tris, brush.pos, brush.surface, brush.user, brush.dirty = local, origin, 2, True, True
    _collision_snapshot("capturar-geometria", coalesce=False)
    _collision_brushes.append(brush)
    _collision_selected = len(_collision_brushes) - 1
    _collision_refresh_overlay()
    return f"Geometría convertida: {len(result)} caras" + (f" · {skipped} partes con alfa omitidas" if skipped else "")


def _collision_auto_face_budget():
    if _container is None or _format is None: return 0
    try:
        from app.core import formato
        limit = int(formato.LIMITE.get(_format, 0))
        current_size = len(_container.rebuild())
    except Exception:
        return 0
    if not limit or current_size >= limit: return 0
    return max(200, int((limit - current_size) / 110))

def collision_bake_settings():
    return dict(_collision_bake_config)


_collision_bake_config = {
    "slope": 60.0, "detail": 15.0, "max_faces": 0, "walls": True,
    "process_original": True, "skip_alpha": True, "height": 0.0,
    "flatten": False, "compensate": False,
}


def configure_collision_bake(slope=60.0, detail=15.0, max_faces=0, walls=True,
                             process_original=True, skip_alpha=True, height=0.0,
                             flatten=False, compensate=False):
    import math
    values = {"slope": float(slope), "detail": float(detail),
              "max_faces": int(max_faces), "walls": bool(walls),
              "process_original": bool(process_original), "skip_alpha": bool(skip_alpha),
              "height": float(height), "flatten": bool(flatten),
              "compensate": bool(compensate)}
    if not math.isfinite(values["slope"]) or not 0 <= values["slope"] <= 90:
        raise ValueError("La pendiente debe estar entre 0° y 90°.")
    if not math.isfinite(values["detail"]) or not 0 <= values["detail"] <= 45:
        raise ValueError("La simplificación debe estar entre 0° y 45°.")
    if not 0 <= values["max_faces"] <= 20000:
        raise ValueError("El máximo de caras debe estar entre 0 y 20000 (0 = automático).")
    if not math.isfinite(values["height"]) or abs(values["height"]) > 2000:
        raise ValueError("La altura debe estar entre -2000 y 2000.")
    _collision_bake_config.update(values)
    return "Ajustes de colisión guardados."


def apply_collision_brushes(slope=None, detail=None, max_faces=None, walls=None,
                            process_original=None, height=None, flatten=None, compensate=None):
    global _model, _collision_edit_mode, _collision_selected, _collision_backup
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa.")
    if not _collision_brushes and not _collision_removed_surfaces:
        raise RuntimeError("No hay piezas de colisión para aplicar.")
    from app.core import collision
    settings = collision_bake_settings()
    for key, value in (("slope", slope), ("detail", detail), ("max_faces", max_faces),
                       ("walls", walls), ("process_original", process_original),
                       ("height", height), ("flatten", flatten), ("compensate", compensate)):
        if value is not None: settings[key] = value
    configure_collision_bake(**settings)
    settings = collision_bake_settings()
    if _collision_target_ex is not None: return _apply_destructible_collision_brushes(settings)
    if _format == "BT3":
        from app.core.BT3 import collision_BT3 as codec
    elif _format == "TTT": codec = collision
    else: raise ValueError("Formato de mapa desconocido.")
    dirty_surfaces = {int(b.surface) for b in _collision_brushes
                      if not getattr(b, "user", True) and getattr(b, "dirty", False)}
    skip_surfaces = dirty_surfaces | set(_collision_removed_surfaces)
    grouped = {}
    for brush in _collision_brushes:
        if brush.kind != "recorte" and (getattr(brush, "user", True) or getattr(brush, "dirty", False)):
            grouped.setdefault(int(brush.surface), []).extend(brush.triangles())
    if settings["process_original"] and getattr(_model, "sp2", None):
        for surface, triangles in collision.existing_by_flag(_model).items():
            if int(surface) in skip_surfaces: continue
            grouped.setdefault(int(surface), []).extend(
                [tuple((v[0], v[2], -v[1]) for v in tri) for tri in triangles])
    prepared, total_before = [], 0
    for surface, triangles in sorted(grouped.items()):
        game_tris = [tuple((float(v[0]), -float(v[2]), float(v[1])) for v in tri) for tri in triangles]
        tolerance = collision.tolerancia(game_tris)
        local_verts, local_faces = collision.weld(game_tris, tolerance)
        slope = None if float(settings["slope"]) >= 90 else float(settings["slope"])
        local_faces, local_planes = collision.filter_faces(local_verts, local_faces, slope,
            min_area=max(1e-6, tolerance * tolerance * 0.5), orient=False)
        local_faces, local_planes = collision.simplify(local_verts, local_faces, local_planes,
            float(settings["detail"]), orient=False)
        if local_faces: prepared.append((surface, local_verts, local_faces, local_planes)); total_before += len(local_faces)
    verts, faces, planes, flags = [], [], [], []
    generated_count = 0
    budget = int(settings["max_faces"]) or _collision_auto_face_budget()
    for surface, local_verts, local_faces, local_planes in prepared:
        if budget and total_before > budget and len(local_faces) > 4:
            target = max(4, int(round(budget * len(local_faces) / total_before)))
            if target < len(local_faces):
                local_verts, local_faces, _error = collision.decimar(local_verts, local_faces, objetivo=target, detalle=False)
                local_planes = [collision.plane_of(local_verts, face) for face in local_faces]
                valid = [(face, plane) for face, plane in zip(local_faces, local_planes) if plane is not None]
                local_faces, local_planes = [x[0] for x in valid], [x[1] for x in valid]
        base = len(verts)
        verts.extend(local_verts)
        faces.extend(tuple(int(i) + base for i in face) for face in local_faces)
        planes.extend(local_planes)
        flags.extend(collision.flag_for(surface, plane, mark_walls=settings["walls"]) for plane in local_planes)
        generated_count += len(local_faces)
    if settings["flatten"] and generated_count: verts, _flat_height = collision.flatten(verts, faces[:generated_count])
    if settings["height"] and generated_count: verts = collision.offset(verts, float(settings["height"]))
    if settings["compensate"] and generated_count and getattr(_model, "sp2", None):
        ref_verts, ref_faces, _ref_planes, _ref_flags = collision.existing_mesh(_model)
        if ref_faces:
            sag = collision.sag(verts, faces[:generated_count], ref_verts, ref_faces,
                                limit=max(2.0, float(settings["detail"]) * 1.5))
            if sag > 0.5: verts = collision.offset(verts, -float(sag))
    if not settings["process_original"] and getattr(_model, "sp2", None):
        old_verts, old_faces, old_planes, old_flags = collision.existing_mesh(_model)
        keep = [i for i, flag in enumerate(old_flags) if (int(flag) & 255) not in skip_surfaces]
        if keep:
            base = len(verts)
            verts.extend(old_verts)
            faces.extend(tuple(int(i) + base for i in old_faces[i]) for i in keep)
            planes.extend(old_planes[i] for i in keep)
            flags.extend(old_flags[i] for i in keep)
    if not faces and _collision_removed_surfaces:
        edited = codec.clear(_model) if _format == "BT3" else codec.clear(_model.data)
        parsed = _parse_map(edited, _format)
        built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
        if not built.draws: raise ValueError("La eliminación dejó el mapa sin geometría visible.")
        _collision_snapshot("generar-colision", coalesce=False, include_map=True)
        _container.set_entry(_entry_index, edited)
        _model = parsed
        camera_target, camera_distance = _renderer.camera.target.copy(), _renderer.camera.distance
        _renderer.set_scene(built)
        _renderer.camera.target, _renderer.camera.distance = camera_target, camera_distance
        _collision_edit_mode, _collision_selected, _collision_selected_indices, _collision_backup = False, -1, set(), None
        _collision_backup_removed_surfaces = None
        _collision_removed_surfaces.clear()
        _load_collision_brushes(parsed, _format)
        _collision_refresh_overlay()
        return "Todas las superficies de colisión fueron eliminadas."
    if not faces: raise ValueError("No quedan caras válidas para hornear.")
    cells = codec.grid_from_map(_model) or codec.build_grid(verts, faces)
    cells, outside = collision.assign(cells, verts, faces)
    total = sum(len(cell.get("faces", [])) for cell in cells)
    if not total: raise ValueError("Las piezas quedan fuera de la rejilla SP2 del mapa.")
    edited = codec.write(_model, cells, verts, faces, planes, flags) if _format == "BT3" else codec.write(_model.data, cells, verts, faces, planes, flags)
    parsed = _parse_map(edited, _format)
    built = __import__("app.viewer3d.scene", fromlist=["build"]).build(parsed)
    if not built.draws: raise ValueError("El mapa resultante no contiene geometría visible.")
    _collision_snapshot("generar-colision", coalesce=False, include_map=True)
    _container.set_entry(_entry_index, edited)
    _model = parsed
    camera_target, camera_distance = _renderer.camera.target.copy(), _renderer.camera.distance
    _renderer.set_scene(built)
    _renderer.camera.target, _renderer.camera.distance = camera_target, camera_distance
    _collision_edit_mode, _collision_selected, _collision_selected_indices, _collision_backup = False, -1, set(), None
    _collision_backup_removed_surfaces = None
    _load_collision_brushes(parsed, _format)
    _collision_refresh_overlay()
    if _renderer.initialized: _renderer._upload_lines()
    return f"Colisión aplicada · {generated_count} caras procesadas · {len(faces)} totales · {len(cells)} celdas · {outside} fuera de la rejilla"

def import_collision_obj(path: str, scale: float = 1.0, axis: str = "Y"):
    global _collision_selected
    if not _collision_edit_mode:
        raise RuntimeError("Entra primero en modo edición de colisiones.")
    import numpy as np
    from app.core import obj, brushes
    path = str(path)
    if not path.lower().endswith(".obj"):
        raise ValueError("Selecciona un archivo OBJ.")
    parsed = obj.leer(path, float(scale), str(axis))
    pieces = obj.colocar(parsed["piezas"], [0.0, 0.0, 0.0])
    triangles = [tuple(tuple(float(c) for c in v[:3]) for v in tri)
                 for piece in pieces for tri in piece["tris"]]
    if not triangles:
        raise ValueError("El OBJ no contiene caras triangulables.")
    local, origin = brushes.centered(triangles)
    brush = brushes.Brush(brushes.MESH, parsed["nombre"] or "OBJ",
                          origin, [1.0, 1.0, 1.0],
                          tris=np.asarray(local, dtype=np.float32), surface=2)
    brush.user = True
    brush.dirty = True
    _collision_snapshot("importar-obj", coalesce=False)
    _collision_brushes.append(brush)
    _collision_selected = len(_collision_brushes) - 1
    _collision_refresh_overlay()
    return f"OBJ importado como colisión · {len(triangles)} triángulos"


def reduce_collision_mesh(percent: int = 50):
    if not _collision_edit_mode: raise RuntimeError("Entra primero en modo edición de colisiones.")
    import numpy as np
    from app.core import brushes, malla
    percent = int(percent)
    if not 1 <= percent <= 100: raise ValueError("El porcentaje debe estar entre 1 y 100.")
    selected = sorted(_collision_selected_indices or ({_collision_selected} if _collision_selected >= 0 else set()))
    targets = [_collision_brushes[i] for i in selected if 0 <= i < len(_collision_brushes)]
    targets = [b for b in targets if b.kind == brushes.MESH and b.tris is not None]
    if not targets: raise RuntimeError("Selecciona una o varias piezas de malla reducibles.")
    total_before = sum(len(b.tris) for b in targets)
    _collision_snapshot("reducir-mallas", coalesce=False)
    total_after = 0
    for brush in targets:
        source = [tuple(tuple(float(c) for c in v) + (0.0, 0.0, 0) for v in tri) for tri in brush.tris]
        goal = max(4, len(source) * percent // 100)
        reduced = malla.reducir(source, goal)
        if not reduced: raise ValueError("La reducción no produjo una malla válida.")
        candidate = np.asarray([[v[:3] for v in tri] for tri in reduced], dtype=np.float32)
        if candidate.ndim != 3 or candidate.shape[1:] != (3, 3) or not np.isfinite(candidate).all():
            raise ValueError("La malla reducida no supera la validación geométrica.")
        brush.tris = candidate; brush._clave = None; brush._hclave = None; brush.firma = None; brush.dirty = True
        total_after += len(candidate)
    _collision_refresh_overlay()
    return f"{len(targets)} mallas reducidas · {total_before} → {total_after} triángulos"

def start_collision_clip():
    global _collision_selected
    if not _collision_edit_mode:
        raise RuntimeError("Entra primero en modo edición de colisiones.")
    from app.core import brushes
    source, _skipped = _collision_source_triangles(
        skip_alpha=collision_bake_settings()["skip_alpha"])
    points = [point for triangle in source for point in triangle]
    center = [
        sum(point[axis] for point in points) / len(points) if points else 0.0
        for axis in range(2)
    ] + [0.0]
    clip = brushes.make(brushes.CLIP, center, 100.0, 4000.0)
    clip.name = "Recorte cilíndrico"
    _collision_snapshot("crear-recorte", coalesce=False)
    _collision_brushes.append(clip)
    _collision_selected = len(_collision_brushes) - 1
    _collision_refresh_overlay()
    return "Recorte cilíndrico preparado. Ajusta su posición y radio y confirma el corte."


def finish_collision_clip(slope=None, detail=None):
    global _collision_selected
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        raise RuntimeError("No hay un recorte seleccionado.")
    import numpy as np
    from app.core import brushes, collision
    from app.viewer3d.scene import conv
    clip = _collision_brushes[_collision_selected]
    if clip.kind != brushes.CLIP:
        raise RuntimeError("La pieza seleccionada no es un recorte cilíndrico.")
    settings = collision_bake_settings()
    slope = settings["slope"] if slope is None else float(slope)
    detail = settings["detail"] if detail is None else float(detail)
    source, skipped = _collision_source_triangles(skip_alpha=settings["skip_alpha"])
    game = [tuple((v[0], -v[2], v[1]) for v in tri) for tri in source]
    verts, faces = collision.weld(game)
    faces, _planes = collision.filter_faces(verts, faces, None if float(slope) >= 90 else float(slope), orient=False)
    if not faces:
        raise ValueError("Ninguna cara supera el filtro de pendiente.")
    view_tris = [tuple(conv(*verts[i]) for i in face) for face in faces]
    radius = abs(float(clip.size[0])) * 0.5
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError("El radio del recorte debe ser mayor que cero.")
    clipped = collision.clip_to_cylinder(view_tris, clip.pos, radius)
    if not clipped:
        raise ValueError("El cilindro no intersecta la geometría seleccionada.")
    draped = collision.drape(clipped, clip.pos, radius)
    final_game = [tuple((v[0], -v[2], v[1]) for v in tri) for tri in draped]
    v2, f2 = collision.weld(final_game)
    f2, p2 = collision.filter_faces(v2, f2, None, orient=False)
    f2, _p2 = collision.simplify(v2, f2, p2, float(detail), orient=False)
    result = [tuple(conv(*v2[i]) for i in face) for face in f2]
    if not result:
        raise ValueError("El recorte no produjo una malla válida.")
    local, origin = brushes.centered(result)
    mesh = brushes.Brush(brushes.MESH, "Recorte", origin, [1.0, 1.0, 1.0],
                         tris=np.asarray(local, dtype=np.float32), surface=int(clip.surface))
    mesh.user = True
    mesh.dirty = True
    _collision_snapshot("generar-recorte", coalesce=False)
    _collision_brushes.pop(_collision_selected)
    _collision_brushes.append(mesh)
    _collision_selected = len(_collision_brushes) - 1
    _collision_refresh_overlay()
    return f"Recorte generado · {len(result)} triángulos" + (f" · {skipped} partes con alfa omitidas" if skipped else "")


def collision_vertex_count():
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        return 0
    brush = _collision_brushes[_collision_selected]
    if brush.tris is None:
        return 0
    import numpy as np
    points = np.asarray(brush.tris, dtype=np.float64).reshape(-1, 3)
    return len({tuple(np.round(v, 4)) for v in points})


def collision_vertex_label(index: int):
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        raise RuntimeError("Selecciona una pieza de colisión.")
    import numpy as np
    brush = _collision_brushes[_collision_selected]
    groups = {}
    for flat_index, point in enumerate(np.asarray(brush.tris).reshape(-1, 3)):
        groups.setdefault(tuple(np.round(point.astype(float), 4)), []).append(flat_index)
    ordered = sorted(groups.items())
    key, _indices = ordered[int(index)]
    return f"Vértice {int(index) + 1} · ({key[0]:.2f}, {key[1]:.2f}, {key[2]:.2f})"


def transform_collision_vertices(indices, dx, dy, dz, snap=False, mode="move"):
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        raise RuntimeError("Selecciona una pieza de colisión.")
    import numpy as np
    import math
    brush = _collision_brushes[_collision_selected]
    if brush.tris is None: raise RuntimeError("La pieza no contiene vértices editables.")
    values = np.asarray([dx, dy, dz], dtype=np.float64)
    if not np.isfinite(values).all(): raise ValueError("La transformación contiene valores no finitos.")
    flat = np.asarray(brush.tris, dtype=np.float64).reshape(-1, 3).copy()
    groups = {}
    for flat_index, point in enumerate(flat): groups.setdefault(tuple(np.round(point, 4)), []).append(flat_index)
    ordered = sorted(groups.items())
    selected = sorted({int(i) for i in indices})
    if not selected or any(i < 0 or i >= len(ordered) for i in selected):
        raise IndexError("Selecciona uno o varios vértices válidos.")
    points = np.asarray([ordered[i][0] for i in selected], dtype=np.float64)
    if mode == "move":
        for index in selected:
            key, members = ordered[index]
            candidate = np.asarray(key, dtype=np.float64) + values
            if snap:
                selected_keys = {ordered[i][0] for i in selected}
                others = [np.asarray(k, dtype=np.float64) for k, _ in ordered if k not in selected_keys]
                if others:
                    distances = np.linalg.norm(np.asarray(others) - candidate, axis=1)
                    nearest = int(np.argmin(distances))
                    if distances[nearest] <= 2.0: candidate = np.asarray(others[nearest], dtype=np.float64)
            flat[members] = candidate
    elif mode in ("scale", "rotate"):
        center = points.mean(axis=0)
        if mode == "scale":
            if np.any(np.abs(values) < 1e-5): raise ValueError("Los factores de escala no pueden ser cero.")
            matrix = np.diag(values)
        else:
            rx, ry, rz = np.radians(values)
            cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
            mx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]], dtype=np.float64)
            my = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=np.float64)
            mz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]], dtype=np.float64)
            matrix = mz @ my @ mx
        for index in selected:
            key, members = ordered[index]
            flat[members] = center + matrix @ (np.asarray(key, dtype=np.float64) - center)
    else:
        raise ValueError("Operación de vértices desconocida.")
    if not np.isfinite(flat).all() or np.max(np.abs(flat)) > 1e7:
        raise ValueError("La edición produciría coordenadas fuera de rango.")
    brush.tris = flat.reshape(-1, 3, 3).astype(np.float32)
    brush._clave = None; brush._hclave = None; brush.firma = None; brush.dirty = True
    _collision_refresh_overlay()
    action = "desplazados" if mode == "move" else "transformados"
    return f"{len(selected)} vértices {action} · {mode} aplicado" + (" con imán" if snap and mode == "move" else "")

def transform_collision_vertex(index, dx, dy, dz):
    return transform_collision_vertices([index], dx, dy, dz, False)


def delete_collision_vertices(indices):
    global _collision_selected, _collision_selected_indices
    if not _collision_edit_mode or not 0 <= _collision_selected < len(_collision_brushes):
        raise RuntimeError("Selecciona una pieza de colisión.")
    import numpy as np
    brush = _collision_brushes[_collision_selected]
    if brush.tris is None: raise RuntimeError("La pieza no contiene vértices editables.")
    flat = np.asarray(brush.tris, dtype=np.float64).reshape(-1, 3)
    groups = {}
    for flat_index, point in enumerate(flat): groups.setdefault(tuple(np.round(point, 4)), []).append(flat_index)
    ordered = sorted(groups.items())
    selected = sorted({int(i) for i in indices})
    if not selected or any(i < 0 or i >= len(ordered) for i in selected):
        raise IndexError("Selecciona uno o varios vértices válidos.")
    remove_triangles = {flat_index // 3 for index in selected for flat_index in ordered[index][1]}
    remaining = [tri for i, tri in enumerate(np.asarray(brush.tris)) if i not in remove_triangles]
    removed = len(remove_triangles)
    if not remaining:
        if not getattr(brush, "user", True): _collision_removed_surfaces.add(int(brush.surface))
        _collision_brushes.pop(_collision_selected)
        _collision_selected = min(_collision_selected, len(_collision_brushes) - 1)
        _collision_selected_indices = {_collision_selected} if _collision_selected >= 0 else set()
    else:
        brush.tris = np.asarray(remaining, dtype=np.float32)
        brush._clave = None
        brush._hclave = None
        brush.firma = None
        brush.dirty = True
    _collision_refresh_overlay()
    return f"{len(selected)} vértices seleccionados · {removed} triángulos eliminados"





def _texture_animation_model():
    if _format != "BT3":
        raise RuntimeError("El editor de animaciones UTX es exclusivo de BT3.")
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa BT3.")
    from app.core.BT3 import bma3_BT3
    parsed = bma3_BT3.parse(_model.data, load_vertices=True)
    return bma3_BT3, parsed


def _texture_animation_selected_subgroups(parsed):
    indices = sorted(_selected_parts) if _selected_parts else [_selected_part]
    selected = {}
    for part_index in indices:
        if not 0 <= part_index < len(parsed.parts):
            continue
        part = parsed.parts[part_index]
        subgroup = next(
            (item for item in parsed.subgroups
             if item.group == part.group and item.index == part.subgroup),
            None,
        )
        if subgroup is not None:
            selected[subgroup.offset] = subgroup
    return list(selected.values())


def texture_animation_payload() -> str:
    """Ciclos UTX BT3 y miniaturas de sus texturas, con los datos del codec PC."""
    import base64
    import io
    import json
    from PIL import Image
    codec, parsed = _texture_animation_model()
    from app.core.BT3 import ctex_BT3
    images = []
    for texture in parsed.textures:
        image, error = ctex_BT3.decode(parsed.data, texture)
        preview = ""
        if image is not None:
            try:
                thumb = image.convert("RGBA")
                try:
                    thumb.thumbnail((96, 96), Image.Resampling.LANCZOS)
                    buffer = io.BytesIO()
                    thumb.save(buffer, format="PNG")
                    preview = base64.b64encode(buffer.getvalue()).decode("ascii")
                finally:
                    thumb.close()
            finally:
                image.close()
        images.append({
            "index": int(texture.index), "width": int(texture.width),
            "height": int(texture.height), "colors": int(texture.n_colors),
            "preview": preview, "error": str(error or ""),
        })
    cycles = [{
        "sourceIndex": int(item.index), "kind": int(item.kind),
        "value": float(item.value), "refs": [int(ref) for ref in item.refs],
    } for item in parsed.utx]
    selected = _texture_animation_selected_subgroups(parsed)
    assignments = []
    for subgroup in selected:
        cycle_index = next(
            (item.index for item in parsed.utx if item.offset == subgroup.utx_off),
            -1,
        ) if subgroup.utx_off else -1
        assignments.append({
            "group": int(subgroup.group), "subgroup": int(subgroup.index),
            "texture": int(subgroup.tex_index), "cycle": int(cycle_index),
        })
    return json.dumps({
        "format": "BT3", "cycles": cycles, "textures": images,
        "selectedSubgroups": assignments, "maxFrames": 16,
        "durationScale": 0.25,
    }, ensure_ascii=False)


def _write_texture_animation_cycles(cycles, assignment_override=None, base_data=None) -> str:
    global _model
    codec, parsed = _texture_animation_model()
    if base_data is not None:
        parsed = codec.parse(base_data, load_vertices=True)
    old_assignments = {}
    for subgroup in parsed.subgroups:
        if subgroup.utx_off:
            old = next((item.index for item in parsed.utx
                        if item.offset == subgroup.utx_off), None)
            if old is not None:
                old_assignments[subgroup.offset] = old
    source_to_new = {}
    normalized = []
    for new_index, item in enumerate(cycles):
        source = int(item.get("sourceIndex", -1))
        if source >= 0:
            if source in source_to_new:
                raise ValueError("Una animación no puede duplicar su índice de origen.")
            source_to_new[source] = new_index
        refs = [int(ref) for ref in item.get("refs", [])]
        if not refs or len(refs) > 16:
            raise ValueError("Cada animación debe contener entre 1 y 16 imágenes.")
        if any(ref < 0 or ref >= len(parsed.textures) for ref in refs):
            raise IndexError("Una animación referencia una textura inexistente.")
        base = parsed.textures[refs[0]]
        for ref in refs[1:]:
            texture = parsed.textures[ref]
            if (texture.width, texture.height) != (base.width, base.height):
                raise ValueError("Todas las imágenes de un ciclo deben tener las mismas dimensiones.")
        kind = int(item.get("kind", 1))
        if kind not in (0, 1):
            raise ValueError("Modo UTX no válido.")
        value = float(item.get("value", 0.5))
        if not 0.08 <= value <= 6.0:
            raise ValueError("La duración UTX debe estar entre 0.02 y 1.5 segundos.")
        normalized.append({"kind": kind, "value": value, "refs": refs})

    assignments = {}
    for offset, old_index in old_assignments.items():
        assignments[offset] = source_to_new.get(old_index)
    if assignment_override:
        assignments.update(assignment_override)
    edited = codec.escribir_utx(parsed, normalized, assignments, aplicar=False)
    updated = codec.parse(edited, load_vertices=True)
    _record_texture_undo(_entry_index, "editar animaciones de textura")
    _container.set_entry(_entry_index, edited)
    _finalize_texture_undo(_entry_index)
    _model = updated
    _sync_texture_animations()
    return "Animaciones UTX guardadas · " + str(len(updated.utx)) + " ciclos."


def save_texture_animations(payload: str) -> str:
    import json
    try:
        data = json.loads(payload)
    except Exception as exc:
        raise ValueError("Los datos de animación no son JSON válido.") from exc
    cycles = data.get("cycles", [])
    if not isinstance(cycles, list):
        raise ValueError("La lista de animaciones no es válida.")
    return _write_texture_animation_cycles(cycles)


def create_texture_animation(texture_index: int) -> str:
    codec, parsed = _texture_animation_model()
    index = int(texture_index)
    if not 0 <= index < len(parsed.textures):
        raise IndexError("Textura inicial fuera de rango.")
    cycles = [{
        "sourceIndex": int(item.index), "kind": int(item.kind),
        "value": float(item.value), "refs": [int(ref) for ref in item.refs],
    } for item in parsed.utx]
    cycles.append({"sourceIndex": -1, "kind": 1, "value": 0.5, "refs": [index]})
    selected = _texture_animation_selected_subgroups(parsed)
    assignment = {}
    if len(selected) == 1:
        subgroup = selected[0]
        if int(subgroup.tex_index) != index:
            data = codec.set_sub_textura(parsed.data, subgroup, index)
            parsed = codec.parse(data, load_vertices=True)
            subgroup = next(item for item in parsed.subgroups
                            if item.group == selected[0].group and item.index == selected[0].index)
        assignment[subgroup.offset] = len(cycles) - 1
    return _write_texture_animation_cycles(cycles, assignment, parsed.data)


def assign_texture_animation(cycle_index: int) -> str:
    codec, parsed = _texture_animation_model()
    index = int(cycle_index)
    if not 0 <= index < len(parsed.utx):
        raise IndexError("Animación UTX fuera de rango.")
    cycle = parsed.utx[index]
    if not cycle.refs:
        raise ValueError("La animación no tiene textura inicial.")
    base = int(cycle.refs[0])
    selected = _texture_animation_selected_subgroups(parsed)
    if not selected:
        raise RuntimeError("Selecciona una superficie del mapa.")
    data = parsed.data
    assignment = {}
    for subgroup in selected:
        if int(subgroup.tex_index) != base:
            data = codec.set_sub_textura(data, subgroup, base)
        assignment[subgroup.offset] = index
    if data != parsed.data:
        parsed = codec.parse(data, load_vertices=True)
    # The UTX writer must start from the texture-adjusted map bytes.
    parsed.data = data
    return _write_texture_animation_cycles([{
        "sourceIndex": int(item.index), "kind": int(item.kind),
        "value": float(item.value), "refs": [int(ref) for ref in item.refs],
    } for item in parsed.utx], assignment, data)


def unassign_texture_animation() -> str:
    codec, parsed = _texture_animation_model()
    selected = _texture_animation_selected_subgroups(parsed)
    if not selected:
        raise RuntimeError("Selecciona una superficie del mapa.")
    assignment = {item.offset: None for item in selected}
    cycles = [{
        "sourceIndex": int(item.index), "kind": int(item.kind),
        "value": float(item.value), "refs": [int(ref) for ref in item.refs],
    } for item in parsed.utx]
    return _write_texture_animation_cycles(cycles, assignment)


def delete_texture_animation(cycle_index: int) -> str:
    codec, parsed = _texture_animation_model()
    index = int(cycle_index)
    if not 0 <= index < len(parsed.utx):
        raise IndexError("Animación UTX fuera de rango.")
    cycles = [{
        "sourceIndex": int(item.index), "kind": int(item.kind),
        "value": float(item.value), "refs": [int(ref) for ref in item.refs],
    } for item in parsed.utx if item.index != index]
    return _write_texture_animation_cycles(cycles)

def object_texture_library_payload() -> str:
    """Devuelve miniaturas de las texturas de objetos animados BT3."""
    import base64
    import io
    import json
    if _format != "BT3" or _container is None:
        raise RuntimeError("Las texturas de objetos animados solo están disponibles en BT3.")
    from PIL import Image
    from app.core.BT3 import epck_BT3
    entries = getattr(_container, "entries", None)
    if entries is None or len(entries) <= epck_BT3.ENTRADA:
        return json.dumps({"objects": []})
    objects = epck_BT3.objetos(entries[epck_BT3.ENTRADA].data)
    result = []
    for object_index, obj in enumerate(objects):
        textures = []
        for texture_index, image in enumerate(epck_BT3.imagenes(obj)):
            if image is None:
                textures.append({
                    "index": texture_index, "width": 0, "height": 0,
                    "colors": 0, "bytes": 0, "preview": "", "error": "sin imagen",
                })
                continue
            try:
                width, height = image.size
                texture = epck_BT3.texturas(obj)[texture_index]
                preview = image.copy()
                preview.thumbnail((112, 112), Image.Resampling.LANCZOS)
                buffer = io.BytesIO()
                preview.save(buffer, format="PNG")
                textures.append({
                    "index": texture_index, "width": width, "height": height,
                    "colors": int(texture.n_colors), "bytes": int(texture.pix_size),
                    "preview": base64.b64encode(buffer.getvalue()).decode("ascii"),
                    "error": "",
                })
                preview.close()
            finally:
                image.close()
        result.append({"index": object_index, "textures": textures})
    return json.dumps({"objects": result})


def replace_object_texture_at(object_index: int, texture_index: int, path: str) -> str:
    """Reemplaza una textura de objeto usando epck_BT3.reemplazar y reconstruir."""
    if _format != "BT3" or _container is None:
        raise RuntimeError("Las texturas de objetos animados solo están disponibles en BT3.")
    from PIL import Image
    from app.core.BT3 import epck_BT3
    entries = getattr(_container, "entries", None)
    if entries is None or len(entries) <= epck_BT3.ENTRADA:
        raise ValueError("El paquete no contiene la entrada EPCK de objetos.")
    objects = epck_BT3.objetos(entries[epck_BT3.ENTRADA].data)
    object_index, texture_index = int(object_index), int(texture_index)
    if not 0 <= object_index < len(objects):
        raise IndexError("Índice de objeto fuera de rango.")
    if not 0 <= texture_index < len(epck_BT3.texturas(objects[object_index])):
        raise IndexError("Índice de textura del objeto fuera de rango.")
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        objects[object_index] = epck_BT3.reemplazar(objects[object_index], texture_index, image)
    finally:
        image.close()
    edited = epck_BT3.construir(objects)
    _record_texture_undo(epck_BT3.ENTRADA, "reemplazar textura de objeto")
    _container.set_entry(epck_BT3.ENTRADA, edited)
    _finalize_texture_undo(epck_BT3.ENTRADA)
    return f"Textura {texture_index + 1} del objeto {object_index + 1} reemplazada."


def export_object_texture_at(object_index: int, texture_index: int, path: str) -> str:
    """Exporta una textura de objeto a PNG con el decodificador EPCK original."""
    if _format != "BT3" or _container is None:
        raise RuntimeError("Las texturas de objetos animados solo están disponibles en BT3.")
    from app.core.BT3 import epck_BT3
    entries = getattr(_container, "entries", None)
    if entries is None or len(entries) <= epck_BT3.ENTRADA:
        raise ValueError("El paquete no contiene la entrada EPCK de objetos.")
    objects = epck_BT3.objetos(entries[epck_BT3.ENTRADA].data)
    object_index, texture_index = int(object_index), int(texture_index)
    if not 0 <= object_index < len(objects):
        raise IndexError("Índice de objeto fuera de rango.")
    images = epck_BT3.imagenes(objects[object_index])
    if not 0 <= texture_index < len(images):
        raise IndexError("Índice de textura del objeto fuera de rango.")
    image = images[texture_index]
    if image is None:
        raise ValueError("La textura seleccionada no se pudo decodificar.")
    try:
        image.save(path, format="PNG")
    finally:
        image.close()
    return f"Textura {texture_index + 1} del objeto {object_index + 1} exportada."


def _special_texture_entries():
    """Resuelve las entradas especiales con los mismos índices del editor PC."""
    if _container is None:
        raise RuntimeError("Primero abre un paquete de mapa.")
    entries = getattr(_container, "entries", None)
    if entries is None:
        raise RuntimeError("El contenedor no expone sus entradas.")
    if _format == "BT3":
        from app.core.BT3 import agua_BT3, tormenta_BT3, ctex_BT3
        definitions = [
            (5, "Nubes"), (10, "Partículas de ambiente"),
            (13, "Tormenta"), (19, "Luna"), (20, "Barrera del mapa"),
            (12, "Agua/Lava"), (17, "Efecto del escenario"), (9, "Relieve"),
        ]
        result = []
        for entry_index, name in definitions:
            if entry_index >= len(entries):
                continue
            data = entries[entry_index].data
            try:
                if entry_index == 12:
                    textures = agua_BT3.parse(data).texturas
                elif entry_index == 13:
                    textures = tormenta_BT3.texturas(data)
                else:
                    textures = ctex_BT3.parse(data, 0)
                if entry_index == 9:
                    textures = [texture for texture in textures if texture.width >= agua_BT3.LADO_MINIMO]
            except Exception:
                textures = []
            result.append((entry_index, name, data, textures))
        return result
    from app.core import atex
    definitions = [(10, "Partículas de ambiente"), (19, "Luna"), (20, "Barrera del mapa")]
    result = []
    for entry_index, name in definitions:
        if entry_index >= len(entries):
            continue
        data = entries[entry_index].data
        result.append((entry_index, name, data, atex.parse(data)))
    return result


def special_texture_library_payload() -> str:
    """Miniaturas y metadatos de las texturas especiales BT3/TTT."""
    import base64
    import io
    import json
    from PIL import Image
    if _container is None:
        raise RuntimeError("Primero abre un paquete de mapa.")
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as codec
    else:
        from app.core import textures as codec
    result = []
    for entry_index, name, data, textures in _special_texture_entries():
        storm_names = ("Rayo 1", "Rayo 2", "Rayo 3", "Destello 1", "Destello 2", "Destello 3")
        splash_names = ("Primera onda", "Bruma", "Ondas siguientes", "Gotas grandes", "Gotas pequeñas")
        geyser_names = ("Núcleo", "Llama", "Humo", "Chispas")
        for sub_index, texture in enumerate(textures):
            display_name = name
            if entry_index == 13 and len(textures) == len(storm_names):
                display_name = storm_names[sub_index]
            elif entry_index == 17 and len(textures) == len(splash_names):
                display_name = splash_names[sub_index]
            elif entry_index == 17 and len(textures) == len(geyser_names):
                display_name = geyser_names[sub_index]
            try:
                image, error = codec.decode(data, texture)
                if image is None:
                    result.append({
                        "entry": entry_index, "texture": sub_index, "name": display_name,
                        "width": int(texture.width), "height": int(texture.height),
                        "colors": int(texture.n_colors), "bytes": int(texture.pix_size),
                        "preview": "", "error": str(error or "no se pudo decodificar"),
                    })
                    continue
                try:
                    preview = image.copy()
                    preview.thumbnail((112, 112), Image.Resampling.LANCZOS)
                    buffer = io.BytesIO()
                    preview.save(buffer, format="PNG")
                    result.append({
                        "entry": entry_index, "texture": sub_index, "name": display_name,
                        "width": int(texture.width), "height": int(texture.height),
                        "colors": int(texture.n_colors), "bytes": int(texture.pix_size),
                        "preview": base64.b64encode(buffer.getvalue()).decode("ascii"),
                        "error": "",
                    })
                    preview.close()
                finally:
                    image.close()
            except Exception as exc:
                result.append({
                    "entry": entry_index, "texture": sub_index, "name": display_name,
                    "width": int(getattr(texture, "width", 0)),
                    "height": int(getattr(texture, "height", 0)),
                    "colors": int(getattr(texture, "n_colors", 0)),
                    "bytes": int(getattr(texture, "pix_size", 0)),
                    "preview": "", "error": str(exc),
                })
    return json.dumps({"format": _format, "textures": result})


def replace_special_texture_at(entry_index: int, texture_index: int, path: str) -> str:
    """Reemplaza una textura especial mediante el codec nativo del formato."""
    if _container is None:
        raise RuntimeError("Primero abre un paquete de mapa.")
    entry_index, texture_index = int(entry_index), int(texture_index)
    records = {entry: (name, data, textures) for entry, name, data, textures in _special_texture_entries()}
    if entry_index not in records:
        raise IndexError("Entrada especial no disponible.")
    name, data, textures = records[entry_index]
    if not 0 <= texture_index < len(textures):
        raise IndexError("Índice de textura especial fuera de rango.")
    from PIL import Image
    texture = textures[texture_index]
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        if image.size != (texture.width, texture.height):
            image = image.resize((texture.width, texture.height), Image.Resampling.LANCZOS)
        if _format == "BT3":
            from app.core.BT3 import ctex_BT3
            edited = ctex_BT3.replace(data, texture, image)
        else:
            if len(textures) != 1:
                raise ValueError("Esta entrada TTT contiene varias texturas; el editor PC tampoco permite reemplazarlas por separado.")
            from app.core import atex
            marca = 1 if entry_index == 20 else 0
            edited = atex.build(texture.width, texture.height, texture.n_colors, image, marca)
    finally:
        image.close()
    _record_texture_undo(entry_index, f"reemplazar textura especial {name}", data)
    _container.set_entry(entry_index, edited)
    _finalize_texture_undo(entry_index)
    return f"{name}: textura especial {texture_index + 1} reemplazada."



def edit_special_texture_at(entry_index: int, texture_index: int,
                            width: int, height: int, colors: int) -> str:
    """Edita dimensiones/paleta de una textura especial TTT con atex.build."""
    if _format != "TTT" or _container is None:
        raise RuntimeError("La edición avanzada de texturas especiales está disponible aquí solo para TTT.")
    entry_index, texture_index = int(entry_index), int(texture_index)
    records = {entry: (name, data, textures)
               for entry, name, data, textures in _special_texture_entries()}
    if entry_index not in records:
        raise IndexError("Entrada especial no disponible.")
    name, data, textures = records[entry_index]
    if len(textures) != 1 or texture_index != 0:
        raise ValueError("Esta entrada contiene varias texturas; no se pueden editar por separado.")
    width, height, colors = int(width), int(height), int(colors)
    _validate_texture_settings(width, height, colors)
    texture = textures[texture_index]
    if entry_index == 10 and colors != 16:
        raise ValueError("Partículas de ambiente en TTT requieren una paleta de 16 colores.")
    if entry_index == 20 and (width, height) != (64, 64):
        raise ValueError("La Barrera del mapa TTT debe conservar 64×64 píxeles.")
    from PIL import Image
    from app.core import textures as texture_codec, atex
    image, error = texture_codec.decode(data, texture)
    if image is None:
        raise ValueError(error or "No se pudo decodificar la textura especial.")
    try:
        if image.size != (width, height):
            resized = image.resize((width, height), Image.Resampling.LANCZOS)
            image.close()
            image = resized
        marker = 1 if entry_index == 20 else 0
        edited = atex.build(width, height, colors, image, marker)
    finally:
        image.close()
    _record_texture_undo(entry_index, f"editar {name}", data)
    _container.set_entry(entry_index, edited)
    _finalize_texture_undo(entry_index)
    return f"{name} editada · {width}×{height} · {colors} colores."


def delete_special_texture_entry(entry_index: int) -> str:
    """Elimina una entrada especial completa, respetando entradas protegidas."""
    if _container is None:
        raise RuntimeError("Primero abre un paquete de mapa.")
    entry_index = int(entry_index)
    records = {entry: name for entry, name, _data, _textures in _special_texture_entries()}
    if entry_index not in records:
        raise IndexError("Entrada especial no disponible.")
    if entry_index == 9:
        from app.core.BT3 import agua_BT3
        if len(_container.entries) > 12:
            water_data = getattr(_container.entries[12], "data", None)
            if water_data:
                water = agua_BT3.parse(water_data)
                if any(surface.relieve for surface in water.superficies):
                    raise ValueError(
                        "No se puede eliminar Relieve: hay capas de Agua/Lava que lo utilizan. "
                        "Desactiva el relieve en esas capas y vuelve a intentarlo."
                    )
    # Igual que PC: la barrera (entrada 20) se puede eliminar.
    _record_texture_undo(entry_index, f"eliminar {records[entry_index]}")
    _container.set_entry(entry_index, None)
    _finalize_texture_undo(entry_index)
    return f"{records[entry_index]} eliminada."


def export_special_texture_at(entry_index: int, texture_index: int, path: str) -> str:
    """Exporta una textura especial como PNG con el decodificador nativo."""
    if _container is None:
        raise RuntimeError("Primero abre un paquete de mapa.")
    entry_index, texture_index = int(entry_index), int(texture_index)
    records = {entry: (name, data, textures) for entry, name, data, textures in _special_texture_entries()}
    if entry_index not in records:
        raise IndexError("Entrada especial no disponible.")
    name, data, textures = records[entry_index]
    if not 0 <= texture_index < len(textures):
        raise IndexError("Índice de textura especial fuera de rango.")
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as codec
    else:
        from app.core import textures as codec
    image, error = codec.decode(data, textures[texture_index])
    if image is None:
        raise ValueError(error or "La textura especial no se pudo decodificar.")
    try:
        image.save(path, format="PNG")
    finally:
        image.close()
    return f"{name}: textura especial {texture_index + 1} exportada."

def export_texture_archive(path: str) -> str:
    """Exporta todas las texturas estándar decodificables en un ZIP PNG."""
    import io
    import zipfile
    if _model is None:
        raise RuntimeError("Primero abre un mapa.")
    if _format == "BT3":
        from app.core.BT3 import ctex_BT3 as texture_codec
    else:
        from app.core import textures as texture_codec
    exported = 0
    skipped = []
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for index, texture in enumerate(_model.textures):
            problems = texture_codec.check(texture, len(_model.data))
            if problems:
                skipped.append(f"{index + 1}: {'; '.join(problems)}")
                continue
            image, error = texture_codec.decode(_model.data, texture)
            if image is None:
                skipped.append(f"{index + 1}: {error or 'no se pudo decodificar'}")
                continue
            try:
                buffer = io.BytesIO()
                image.save(buffer, format="PNG")
                archive.writestr(f"textura_{index + 1:03d}.png", buffer.getvalue())
                exported += 1
            finally:
                image.close()
    if not exported:
        raise ValueError("No se pudo exportar ninguna textura. " + " | ".join(skipped))
    suffix = f" · omitidas {len(skipped)}" if skipped else ""
    return f"{exported} texturas exportadas en ZIP{suffix}"
