"""Compatibility helpers for locating bundled application resources."""
from __future__ import annotations

import os

from . import platform_paths


def base():
    return str(platform_paths.resource_root())


def ruta(*parts):
    return os.path.join(base(), *parts)


def assets(*parts):
    return ruta("assets", *parts)


def tools(*parts):
    return ruta("tools", *parts)


def icono():
    return assets("icon.ico")
