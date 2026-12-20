"""Small JSON-backed settings store with no Qt dependency."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

_MEMORY: dict[str, Any] = {}


def _config_path() -> Path:
    override = os.environ.get("TENKAICHI_MAP_EDITOR_CONFIG")
    if override:
        return Path(override).expanduser()

    android_private = os.environ.get("ANDROID_PRIVATE")
    if android_private:
        return Path(android_private) / "tenkaichi-map-editor" / "settings.json"

    xdg_home = os.environ.get("XDG_CONFIG_HOME")
    if xdg_home:
        return Path(xdg_home) / "tenkaichi-map-editor" / "settings.json"

    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "Tenkaichi Map Editor" / "settings.json"

    try:
        home = Path.home()
    except RuntimeError:
        home = Path.cwd()
    return home / ".config" / "tenkaichi-map-editor" / "settings.json"


def _read() -> dict[str, Any]:
    try:
        with _config_path().open("r", encoding="utf-8") as stream:
            data = json.load(stream)
        if isinstance(data, dict):
            return data
    except (OSError, ValueError, TypeError):
        pass
    return dict(_MEMORY)


def get_value(key: str, default: Any = None) -> Any:
    return _read().get(key, _MEMORY.get(key, default))


def set_value(key: str, value: Any) -> bool:
    data = _read()
    data[key] = value
    _MEMORY[key] = value

    path = _config_path()
    temporary_path = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_path = tempfile.mkstemp(
            prefix=path.name + ".", suffix=".tmp", dir=str(path.parent)
        )
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary_path, path)
        return True
    except OSError:
        if temporary_path:
            try:
                os.unlink(temporary_path)
            except OSError:
                pass
        return False
