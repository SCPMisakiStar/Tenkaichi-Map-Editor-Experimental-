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
        try:
            lighting_preview_step()
        except Exception:
            pass
        _renderer.render()


def _parse_map(data: bytes, fmt: str):
    if fmt == "BT3":
        from app.core.BT3 import bma3_BT3
        return bma3_BT3.parse(data, load_vertices=True)
    from app.core import bma7
    return bma7.parse(data, load_vertices=True)


def _build_scene():
    from app.viewer3d import scene
    built = scene.build(_model)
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


def open_map(path: str) -> str:
    global _last_path, _container, _entry_index, _model, _format, _selected_part, _selected_parts, _vertex_editor, _vertex_editor_snap
    if _renderer is None:
        raise RuntimeError("El visor todavía no está preparado.")
    from app.core import formato
    fmt, container, entry, model = formato.abrir(path, load_vertices=True)
    built_scene = __import__("app.viewer3d.scene", fromlist=["build"]).build(model)
    if not built_scene.draws:
        raise ValueError("El archivo se reconoce, pero no contiene geometría visible.")
    # Cambiar de mapa debe descartar cualquier estado visual heredado.
    # La selección se establece usando el modelo NUEVO, nunca el anterior.
    _renderer.hidden_parts.clear()
    _renderer.reflection_winding_unsafe = False
    _renderer.set_scene(built_scene)
    _last_path = path
    _container = container
    _entry_index = entry.index
    _model = model
    _format = fmt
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

    _container.set_entry(_entry_index, edited)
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
        problems = texture_codec.check(texture, len(_model.data))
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

    _container.set_entry(_entry_index, edited)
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
    problems = texture_codec.check(texture, len(_model.data))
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
        edited = texture_codec.replace(_model.data, texture, image)
    finally:
        image.close()
    parsed = _parse_map(edited, _format)
    _container.set_entry(_entry_index, edited)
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
    problems = texture_codec.check(texture, len(_model.data))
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


def create_texture(path: str, width: int, height: int, colors: int) -> str:
    """Crea una textura usando el constructor/compactor original de BT3 o TTT."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    width, height, colors = int(width), int(height), int(colors)
    if width < 8 or height < 8 or width > 1024 or height > 1024:
        raise ValueError("El tamaño debe estar entre 8 y 1024 píxeles por lado.")
    if colors not in (16, 256):
        raise ValueError("La paleta debe tener 16 o 256 colores.")
    from PIL import Image
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        if image.size != (width, height):
            image = image.resize((width, height), Image.Resampling.LANCZOS)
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
    _container.set_entry(_entry_index, edited)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {len(_model.textures)} creada · {width}×{height} · {colors} colores"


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
        try:
            lighting_preview_step()
        except Exception:
            pass
        _renderer.render()


def _parse_map(data: bytes, fmt: str):
    if fmt == "BT3":
        from app.core.BT3 import bma3_BT3
        return bma3_BT3.parse(data, load_vertices=True)
    from app.core import bma7
    return bma7.parse(data, load_vertices=True)


def _build_scene():
    from app.viewer3d import scene
    built = scene.build(_model)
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


def open_map(path: str) -> str:
    global _last_path, _container, _entry_index, _model, _format, _selected_part, _selected_parts, _vertex_editor, _vertex_editor_snap
    if _renderer is None:
        raise RuntimeError("El visor todavía no está preparado.")
    from app.core import formato
    fmt, container, entry, model = formato.abrir(path, load_vertices=True)
    built_scene = __import__("app.viewer3d.scene", fromlist=["build"]).build(model)
    if not built_scene.draws:
        raise ValueError("El archivo se reconoce, pero no contiene geometría visible.")
    # Cambiar de mapa debe descartar cualquier estado visual heredado.
    # La selección se establece usando el modelo NUEVO, nunca el anterior.
    _renderer.hidden_parts.clear()
    _renderer.reflection_winding_unsafe = False
    _renderer.set_scene(built_scene)
    _last_path = path
    _container = container
    _entry_index = entry.index
    _model = model
    _format = fmt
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

    _container.set_entry(_entry_index, edited)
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
        problems = texture_codec.check(texture, len(_model.data))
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

    _container.set_entry(_entry_index, edited)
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
    problems = texture_codec.check(texture, len(_model.data))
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
        edited = texture_codec.replace(_model.data, texture, image)
    finally:
        image.close()
    parsed = _parse_map(edited, _format)
    _container.set_entry(_entry_index, edited)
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
    problems = texture_codec.check(texture, len(_model.data))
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


def create_texture(path: str, width: int, height: int, colors: int) -> str:
    """Crea una textura usando el constructor/compactor original de BT3 o TTT."""
    global _model
    if _model is None or _container is None or _entry_index is None:
        raise RuntimeError("Primero abre un mapa editable.")
    width, height, colors = int(width), int(height), int(colors)
    if width < 8 or height < 8 or width > 1024 or height > 1024:
        raise ValueError("El tamaño debe estar entre 8 y 1024 píxeles por lado.")
    if colors not in (16, 256):
        raise ValueError("La paleta debe tener 16 o 256 colores.")
    from PIL import Image
    with Image.open(path) as source:
        image = source.convert("RGBA")
    try:
        if image.size != (width, height):
            image = image.resize((width, height), Image.Resampling.LANCZOS)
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
    _container.set_entry(_entry_index, edited)
    _model = parsed
    _build_scene()
    _sync_selection_visuals()
    return f"Textura {len(_model.textures)} creada · {width}×{height} · {colors} colores"


