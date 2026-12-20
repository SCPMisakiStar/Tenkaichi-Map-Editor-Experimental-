"""Binary-safe duplication of visible map parts for the Android editor.

The operation appends new records and reference arrays, then lets the format
compactor rebuild the container. Collision meshes (SP2) are intentionally not
copied.
"""
import struct


def _align(value, boundary):
    return (value + boundary - 1) // boundary * boundary


def _append(out, payload, boundary):
    offset = _align(len(out), boundary)
    out.extend(b"\\x00" * (offset - len(out)))
    out.extend(payload)
    return offset


def _unique_parts(parts):
    result = []
    seen = set()
    for part in parts:
        key = (part.group, part.index)
        if key not in seen:
            seen.add(key)
            result.append(part)
    return result


def duplicate_ttt(data, model, parts):
    out = bytearray(data)
    parts = _unique_parts(parts)
    if not parts:
        raise ValueError("Selecciona al menos una parte para duplicar.")

    selected = {p.record_off: p for p in parts}
    refs_found = {offset: 0 for offset in selected}
    for node in model.sp1:
        for sub in node.subs:
            for ref in sub.refs:
                if ref in refs_found:
                    refs_found[ref] += 1
    missing = [offset for offset, count in refs_found.items() if not count]
    if missing:
        raise ValueError(
            "No se puede duplicar: una parte seleccionada no tiene referencias SP1."
        )

    # Duplicate display-list payloads and their 32-byte part records.
    clones_by_group = {}
    clone_ids = []
    for part in parts:
        if part.dl_size <= 0 or part.dl_off < 0 or part.dl_off + part.dl_size > len(data):
            raise ValueError("La geometría de una parte seleccionada está fuera del archivo.")
        dl_offset = _append(out, data[part.dl_off:part.dl_off + part.dl_size], 16)
        record = bytearray(data[part.record_off:part.record_off + 32])
        if len(record) != 32:
            raise ValueError("El registro de una parte está incompleto.")
        struct.pack_into("<i", record, 8, dl_offset)
        struct.pack_into("<i", record, 20, dl_offset + part.dl_size)
        record_offset = _append(out, record, 16)
        clones_by_group.setdefault(part.group, []).append((part, record_offset))
        group = model.groups[part.group]
        clone_ids.append(("TTT", part.group, group.n_parts + len(clones_by_group[part.group]) - 1))

    # Rebuild each affected group's pointer table without changing its order.
    for group_index, clones in clones_by_group.items():
        group = model.groups[group_index]
        offsets = [p.record_off for p in group.parts]
        offsets.extend(record_offset for _, record_offset in clones)
        pointer_table = b"".join(struct.pack("<i", value) for value in offsets)
        pointer_offset = _append(out, pointer_table, 4)
        descriptor = model.header.off_groups + 8 * group_index
        struct.pack_into("<i", out, descriptor, len(offsets))
        struct.pack_into("<i", out, descriptor + 4, pointer_offset)

    # Every SP1 sub-object that referenced an original part must also reference
    # its clone. Keep all existing references and append the new ones.
    clone_by_source = {}
    for clones in clones_by_group.values():
        for source, record_offset in clones:
            clone_by_source[source.record_off] = record_offset
    for node in model.sp1:
        for sub in node.subs:
            additions = [clone_by_source[ref] for ref in sub.refs if ref in clone_by_source]
            if not additions:
                continue
            refs = list(sub.refs) + additions
            refs_offset = _append(
                out, b"".join(struct.pack("<i", ref) for ref in refs), 4
            )
            struct.pack_into("<i", out, sub.offset + 4, len(refs))
            struct.pack_into("<i", out, sub.offset + 8, refs_offset)

    struct.pack_into("<i", out, 8, model.header.n_parts + len(parts))
    return bytes(out), clone_ids


def duplicate_bt3(data, model, parts):
    out = bytearray(data)
    parts = _unique_parts(parts)
    if not parts:
        raise ValueError("Selecciona al menos una parte para duplicar.")

    count = int(model.header.n_parts)
    existing_ids = {int(p.gindex) for p in model.parts}
    if existing_ids != set(range(count)):
        raise ValueError(
            "El mapa BT3 tiene identificadores de parte no consecutivos; "
            "se cancela la duplicación para no dañar sus metadatos."
        )
    if count + len(parts) > 0x1000000:
        raise ValueError("El mapa alcanzaría el límite de identificadores BT3.")

    selected = {p.record_off: p for p in parts}
    refs_found = {offset: 0 for offset in selected}
    for node in model.sp1:
        for sub in node.subs:
            for ref in sub.refs:
                if ref in refs_found:
                    refs_found[ref] += 1
    if any(not count for count in refs_found.values()):
        raise ValueError(
            "No se puede duplicar: una parte seleccionada no tiene referencias SP1."
        )

    subgroup_by_key = {(s.group, s.index): s for s in model.subgroups}
    clones_by_subgroup = {}
    clone_by_source = {}
    clone_ids = []
    for serial, part in enumerate(parts):
        if part.dl_size <= 0 or part.dl_off <= 0 or part.dl_off + part.dl_size > len(data):
            raise ValueError("La geometría VIF de una parte está fuera del archivo.")
        dl_offset = _append(out, data[part.dl_off:part.dl_off + part.dl_size], 64)
        subgroup = subgroup_by_key.get((part.group, part.subgroup))
        if subgroup is None:
            raise ValueError("No se encontró el subgrupo original de una parte seleccionada.")
        raw_record = bytearray(data[part.record_off:part.record_off + 16])
        if len(raw_record) != 16:
            raise ValueError("El registro BT3 de una parte está incompleto.")
        new_gindex = count + serial
        raw_record[0:3] = int(new_gindex).to_bytes(3, "little")
        struct.pack_into("<I", raw_record, 8, dl_offset >> 2)
        subgroup_key = (part.group, part.subgroup)
        clones_by_subgroup.setdefault(subgroup_key, []).append(
            (part, bytes(raw_record), new_gindex)
        )
        clone_by_source[part.record_off] = None
        clone_ids.append(("BT3", part.group, new_gindex))

    # A BT3 subgroup stores its 16-byte part records inline, not as pointers.
    for subgroup_key, clones in clones_by_subgroup.items():
        subgroup = subgroup_by_key[subgroup_key]
        original = data[subgroup.ptr_list:subgroup.ptr_list + 16 * subgroup.n_parts]
        if len(original) != 16 * subgroup.n_parts:
            raise ValueError("La tabla de partes de un subgrupo está incompleta.")
        block = original + b"".join(record for _, record, _ in clones)
        pointer_offset = _append(out, block, 64)
        struct.pack_into("<H", out, subgroup.offset + 2, subgroup.n_parts + len(clones))
        struct.pack_into("<I", out, subgroup.offset + 4, pointer_offset >> 2)
        for local_index, (source, _, new_gindex) in enumerate(clones):
            clone_by_source[source.record_off] = pointer_offset + 16 * (subgroup.n_parts + local_index)

    # Extend SP1 references using byte offsets in the parsed model; on disk BT3
    # stores those offsets in four-byte units.
    for node in model.sp1:
        for sub in node.subs:
            additions = [clone_by_source[ref] for ref in sub.refs
                         if ref in clone_by_source and clone_by_source[ref] is not None]
            if not additions:
                continue
            refs = list(sub.refs) + additions
            refs_offset = _append(
                out,
                b"".join(struct.pack("<I", value >> 2) for value in refs),
                4,
            )
            if len(refs) > 0xFFFF:
                raise ValueError("Una referencia SP1 supera el límite de elementos.")
            struct.pack_into("<H", out, sub.offset, len(refs))
            struct.pack_into("<I", out, sub.offset + 4, refs_offset >> 2)

    # part_bytes contains one metadata byte per global part identifier.
    byte_count = _align(count + len(parts), 16)
    metadata = bytearray(byte_count)
    original_metadata = bytes(model.part_bytes)
    metadata[:min(len(original_metadata), byte_count)] = original_metadata[:byte_count]
    for serial, part in enumerate(parts):
        metadata[count + serial] = (
            original_metadata[part.gindex] if part.gindex < len(original_metadata) else 0
        )
    metadata_offset = _append(out, bytes(metadata), 32)
    struct.pack_into("<i", out, 40, count + len(parts))
    struct.pack_into("<i", out, 44, metadata_offset >> 2)
    return bytes(out), clone_ids


def duplicate_parts(data, model, parts, fmt):
    if fmt == "BT3":
        return duplicate_bt3(data, model, parts)
    if fmt == "TTT":
        return duplicate_ttt(data, model, parts)
    raise ValueError("Formato de mapa no compatible con duplicación.")
