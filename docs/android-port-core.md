# Android port: core decoupling

## Stage 1 — language preference storage

The language module previously imported QSettings from PyQt5. This made a
small preference lookup depend on the desktop Qt runtime.

app/core/settings.py now stores preferences as JSON without importing Qt.
The config file path is selected in this order:

1. TENKAICHI_MAP_EDITOR_CONFIG (explicit file path; useful for tests).
2. Android's ANDROID_PRIVATE application directory.
3. XDG_CONFIG_HOME.
4. Windows APPDATA.
5. ~/.config/tenkaichi-map-editor/settings.json.

Writes use a temporary file and os.replace to avoid leaving a partially
written settings file. If persistent storage is unavailable, the current
process retains the value in memory.

app/core/idioma.py now uses this storage backend and has no direct PyQt5
dependency. Its translation lookup and language identifiers remain unchanged.

## Stage 2 — texture codec separation

The shared PS2/DBT texture transformations now live in
`app/core/BT3/texture_codec.py`. The BT3 map-texture module imports this core
codec directly; it no longer imports the PyQt5 DBT viewer.

The desktop DBT viewer now imports its decoding and encoding helpers from the
core codec, keeping the viewer responsible for the Qt interface and file
dialogs. The image renderer used by map conversion is also in
`app/core/texture_render.py`, outside the desktop viewer.

This isolates the DBT and BT3 texture algorithms from the Qt interface. It
does not yet make the entire application Android-ready: other core modules,
OpenGL viewer code, packaging, and native dependencies still need separate
audits.

Run the focused tests from the repository root:

    python -m unittest tests.test_core_settings tests.test_bt3_texture_codec -v
