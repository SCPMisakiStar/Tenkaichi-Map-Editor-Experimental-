# Android collision editor: SP2 format investigation

Branch: `android-port-experiment`

## Findings

The Android map parser already loads the SP2 collision data for both formats. The format-specific readers share the `CollFace`, `CollMesh`, `Sp2Zone`, and `Sp2Sub` data classes, but decode offsets differently.

### Shared logical structure

- The map header identifies the SP2 zone table and its count.
- Each SP2 zone has a 64-byte record containing a collision-mesh reference, neighbor-table metadata, submesh-table metadata, a radius/bounds value, center, and extent.
- A zone can contain a main collision mesh and additional collision submeshes.
- Collision meshes contain BVH metadata, triangle records, vertex data, per-face surface flags, and plane coefficients.
- Vertices are stored with a 16-byte stride; the parser reads the three float coordinates.
- Face records are 32 bytes: a surface/flag word, three vertex indices, and four plane floats.
- Submesh records carry a surface/flag value, an external/destructible reference, and a mesh pointer.

### TTT decoding

File: `app/core/bma7.py`

- SP2 zone records are read as eight signed 32-bit values.
- Zone pointers are interpreted as byte offsets.
- The collision mesh header is read as six signed 32-bit values; its internal pointers are converted from four-byte units to byte offsets.
- Submesh table entries are read as four signed 32-bit values. The mesh pointer is already a byte offset.
- The shared TTT writer is in `app/core/collision.py`.

### BT3 decoding

File: `app/core/BT3/bma3_BT3.py`

- SP2 zone records are read as eight unsigned 32-bit values.
- Several zone pointers are stored in four-byte units and shifted left by two when parsed.
- Collision mesh headers are unsigned 32-bit values; their internal pointers are also converted from four-byte units.
- The parser additionally reads a six-float AABB stored after the mesh header.
- Submesh table entries are unsigned 32-bit values; their mesh pointer is converted from four-byte units.
- BT3-specific write/update logic is in `app/core/BT3/collision_BT3.py`. It has explicit paths to retain existing submeshes, write or remove submeshes, and promote submeshes into a main collision mesh.

## Existing reusable functionality

- `app/core/collision.py` already contains shared collision geometry algorithms: triangle extraction, welding, plane calculation, face filtering, grid/cell assignment, BVH construction, mesh packing, and TTT serialization.
- `app/core/BT3/collision_BT3.py` adapts serialization and SP2 pointer handling for BT3 and preserves BT3-specific submesh metadata.
- `app/viewer3d/scene.py` already extracts SP2 collision triangles and creates collision line overlays for the renderer.
- `app/viewer3d/android_renderer.py` already has a collision-visibility switch and uploads the overlay lines.
- The Android bridge currently exposes collision visibility only. It does not yet expose independent collision selection, editing, material changes, or safe persistence of collision edits.

## Safety constraints for implementation

1. Do not treat BT3 and TTT pointers as interchangeable. Keep format-specific read/write paths.
2. Preserve SP2 zone records, neighbor links, submesh tables, external/destructible references, and unknown/reserved fields unless an operation explicitly owns them.
3. Validate every pointer, count, face index, vertex index, finite coordinate, and buffer range before mutation.
4. Avoid rebuilding or compacting the visual geometry merely to edit SP2 collision data.
5. Keep collision editing separate from visual-part selection and transformation state.
6. Validate round-trip behavior with real BT3 and TTT maps before claiming full compatibility. Current repository fixtures do not provide representative original maps, so synthetic tests alone cannot prove compatibility.

## Android implementation order

1. Collision category in the drawer, separate from general visualization.
2. Collision overlay controls and per-zone/submesh inspection.
3. Collision-only picking and selection.
4. Transform/edit collision geometry with format-aware serialization.
5. Surface/material flag editing.
6. Primitive creation and visual-mesh-to-collision conversion.
7. OBJ collision import.

The first UI change moves the existing collision visibility action into a dedicated `COLISIONES` category. The rest remain planned; they are not represented as implemented controls yet.
