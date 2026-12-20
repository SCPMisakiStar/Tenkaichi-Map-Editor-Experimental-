import unittest
from types import SimpleNamespace

import numpy as np

from app.core import geometry


def make_vertex(x, y, z, offset=16):
    return SimpleNamespace(
        x=float(x), y=float(y), z=float(z),
        offset=offset, raw_pos=(0, 0, 0),
    )


def make_part(vertex, floating=False):
    part = SimpleNamespace(
        dl=SimpleNamespace(
            strips=[SimpleNamespace(vertices=[vertex])],
            offset=0,
            n_strips=0,
        )
    )
    if floating:
        part.subgroup = 0
    return part


class GeometrySafetyTests(unittest.TestCase):
    def test_integer_coordinates_reject_non_finite_values(self):
        self.assertTrue(geometry.points_out_of_range(
            np.array([[np.nan, 0.0, 0.0]]), flotante=False
        ))
        self.assertTrue(geometry.points_out_of_range(
            np.array([[np.inf, 0.0, 0.0]]), flotante=False
        ))

    def test_floating_coordinates_must_fit_float32(self):
        limit = np.finfo(np.float32).max
        self.assertFalse(geometry.points_out_of_range(
            np.array([[limit / 4.0, 0.0, 0.0]]), flotante=True
        ))
        self.assertTrue(geometry.points_out_of_range(
            np.array([[limit * 2.0, 0.0, 0.0]]), flotante=True
        ))

    def test_integer_coordinate_overflow_is_rejected_instead_of_clamped(self):
        vertex = make_vertex(1, 2, 3)
        part = make_part(vertex)
        data = bytearray(256)
        before = bytes(data)
        with self.assertRaisesRegex(ValueError, "rango"):
            geometry.write_points(data, part, [[20000.0, 0.0, 0.0]])
        self.assertEqual(bytes(data), before)
        self.assertEqual((vertex.x, vertex.y, vertex.z), (1.0, 2.0, 3.0))

    def test_write_points_rejects_incomplete_vertex_arrays(self):
        first = make_vertex(1, 2, 3)
        second = make_vertex(4, 5, 6, offset=32)
        part = SimpleNamespace(
            dl=SimpleNamespace(
                strips=[SimpleNamespace(vertices=[first, second])],
                offset=0,
                n_strips=0,
            )
        )
        with self.assertRaisesRegex(ValueError, "cantidad de coordenadas"):
            geometry.write_points(bytearray(256), part, [[0.0, 0.0, 0.0]])
        self.assertEqual((first.x, first.y, first.z), (1.0, 2.0, 3.0))
        self.assertEqual((second.x, second.y, second.z), (4.0, 5.0, 6.0))

    def test_transform_parts_validates_every_part_before_mutating_any(self):
        integer_vertex = make_vertex(1, 1, 1)
        float_vertex = make_vertex(1e37, 1e37, 1e37, offset=64)
        integer_part = make_part(integer_vertex)
        float_part = make_part(float_vertex, floating=True)
        matrix = np.eye(4, dtype=np.float64)
        matrix[:3, :3] *= 100.0
        original = (integer_vertex.x, integer_vertex.y, integer_vertex.z)

        with self.assertRaisesRegex(ValueError, "rango"):
            geometry.transform_parts(
                bytearray(512),
                SimpleNamespace(sp1=[], parts=[integer_part, float_part]),
                [integer_part, float_part],
                matrix,
            )

        self.assertEqual(
            (integer_vertex.x, integer_vertex.y, integer_vertex.z), original
        )
        self.assertEqual(
            (float_vertex.x, float_vertex.y, float_vertex.z),
            (1e37, 1e37, 1e37),
        )


if __name__ == "__main__":
    unittest.main()
