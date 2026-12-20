"""Platform-aware paths for resources and writable application data.

Android frontends should call configure_data_dir() with the private files
directory supplied by their Python/Android runtime during application startup.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

_DATA_DIR: Path | None = None
_RESOURCE_DIR: Path | None = None


def configure_data_dir(path: str | os.PathLike[str] | None) -> None:
    """Set the writable application data directory for the current process."""
    global _DATA_DIR
    _DATA_DIR = Path(path).expanduser() if path is not None else None


def configure_resource_dir(path: str | os.PathLike[str] | None) -> None:
    """Override the read-only resource root (useful for packaged Android apps)."""
    global _RESOURCE_DIR
    _RESOURCE_DIR = Path(path).expanduser() if path is not None else None


def resource_root() -> Path:
    if _RESOURCE_DIR is not None:
        return _RESOURCE_DIR
    override = os.environ.get("TENKAICHI_MAP_EDITOR_RESOURCE_DIR")
    if override:
        return Path(override).expanduser()
    bundle_dir = getattr(sys, "_MEIPASS", None)
    if bundle_dir:
        return Path(bundle_dir) / "app"
    return Path(__file__).resolve().parents[1]


def data_dir() -> Path:
    if _DATA_DIR is not None:
        return _DATA_DIR
    override = os.environ.get("TENKAICHI_MAP_EDITOR_DATA_DIR")
    if override:
        return Path(override).expanduser()
    android_private = os.environ.get("ANDROID_PRIVATE")
    if android_private:
        return Path(android_private) / "tenkaichi-map-editor"
    xdg_home = os.environ.get("XDG_CONFIG_HOME")
    if xdg_home:
        return Path(xdg_home) / "tenkaichi-map-editor"
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "Tenkaichi Map Editor"
    try:
        home = Path.home()
    except RuntimeError:
        home = Path.cwd()
    return home / ".config" / "tenkaichi-map-editor"
