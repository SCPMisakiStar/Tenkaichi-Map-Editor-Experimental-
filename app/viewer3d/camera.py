"""Renderer-independent camera matrices shared by desktop and mobile viewers."""
from __future__ import annotations

import math
import numpy as np


def perspective(fovy: float, aspect: float, near: float, far: float) -> np.ndarray:
    f = 1.0 / math.tan(math.radians(fovy) * 0.5)
    matrix = np.zeros((4, 4), dtype=np.float32)
    matrix[0, 0] = f / max(aspect, 1e-6)
    matrix[1, 1] = f
    matrix[2, 2] = (far + near) / (near - far)
    matrix[2, 3] = 2.0 * far * near / (near - far)
    matrix[3, 2] = -1.0
    return matrix


def ortho(half_h: float, aspect: float, near: float, far: float) -> np.ndarray:
    width = half_h * max(aspect, 1e-6)
    matrix = np.eye(4, dtype=np.float32)
    matrix[0, 0] = 1.0 / width
    matrix[1, 1] = 1.0 / half_h
    matrix[2, 2] = -2.0 / (far - near)
    matrix[2, 3] = -(far + near) / (far - near)
    return matrix


def look_at(eye, target, up) -> np.ndarray:
    eye = np.asarray(eye, dtype=np.float32)
    target = np.asarray(target, dtype=np.float32)
    forward = target - eye
    length = np.linalg.norm(forward)
    forward = forward / length if length > 1e-6 else np.array([0, 1, 0], dtype=np.float32)
    side = np.cross(forward, np.asarray(up, dtype=np.float32))
    length = np.linalg.norm(side)
    side = side / length if length > 1e-6 else np.array([1, 0, 0], dtype=np.float32)
    corrected_up = np.cross(side, forward)
    matrix = np.eye(4, dtype=np.float32)
    matrix[0, :3], matrix[1, :3], matrix[2, :3] = side, corrected_up, -forward
    matrix[0, 3] = -np.dot(side, eye)
    matrix[1, 3] = -np.dot(corrected_up, eye)
    matrix[2, 3] = np.dot(forward, eye)
    return matrix
