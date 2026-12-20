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

## Scope and limitations

This stage only removes Qt from language preference storage. It does not yet
make the complete core Qt-free: BT3 texture decoding/encoding and parts of
format conversion still call desktop texture-viewer helpers. Those are the
next dependency boundaries to isolate.

Run the focused tests from the repository root:

    python -m unittest tests.test_core_settings -v
