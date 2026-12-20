# Android port: platform paths and dependency split

The shared core now has a small platform-path boundary in
`app/core/platform_paths.py`.

- Resource lookup remains compatible with the desktop layout and can be
  redirected with `TENKAICHI_MAP_EDITOR_RESOURCE_DIR` or
  `configure_resource_dir()`.
- Writable data can be redirected with `TENKAICHI_MAP_EDITOR_DATA_DIR` or
  `configure_data_dir()`.
- An Android frontend must pass the private files directory supplied by its
  Android Python runtime to `configure_data_dir()` during startup. Do not
  assume that `ANDROID_PRIVATE` is populated by every runtime.
- `TENKAICHI_MAP_EDITOR_CONFIG` remains available as a settings-file override.

Dependency files:

- `requirements-core.txt`: NumPy and Pillow used by shared format/geometry code.
- `requirements-desktop.txt`: core plus PyQt5 and PyOpenGL.
- `requirements.txt`: backward-compatible alias for the desktop install.

This split does not claim Android wheel compatibility. NumPy/Pillow must be
validated against the selected Android runtime and ABI before choosing a build
system. The desktop requirements and frontend remain unchanged.

Run the platform and core-isolation tests with:

```sh
python -m unittest tests.test_platform_paths tests.test_core_settings
python -m unittest tests.test_core_without_desktop
```
