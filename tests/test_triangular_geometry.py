import dataclasses
import random
import sys
import unittest

from triangular_geometry import (
    COORDINATE_CONVENTION,
    DISCRETIZATION,
    GEOMETRY_SCHEMA,
    INT64_MAX,
    INT64_MIN,
    TriangularGeometry,
    triangular_row_width,
)


class TriangularGeometryTests(unittest.TestCase):
    VECTORS = (
        (1, 1, 1, 1, [1], [0, 1]),
        (5, 1, 2, 10, [5], [0, 5]),
        (1, 5, 3, -2, [1, 1, 1, 1, 1], [0, 1, 2, 3, 4, 5]),
        (5, 5, 2, 1, [1, 2, 3, 4, 5], [0, 1, 3, 6, 10, 15]),
        (2, 5, 1, 0, [1, 1, 2, 2, 2], [0, 1, 2, 4, 6, 8]),
        (5, 2, 3, 100, [1, 5], [0, 1, 6]),
        (4, 7, 2, 17, [1, 2, 2, 3, 3, 4, 4], [0, 1, 3, 5, 8, 11, 15, 19]),
        (7, 4, 2, 17, [1, 3, 5, 7], [0, 1, 4, 9, 16]),
    )

    def test_step14b_vectors_widths_offsets_capacities_and_intervals(self):
        for x, y, z, start, widths, offsets in self.VECTORS:
            with self.subTest(x=x, y=y, z=z):
                domain = TriangularGeometry(x, y, z, start)
                self.assertEqual(domain.widths, tuple(widths))
                self.assertEqual(domain.row_offsets, tuple(offsets))
                self.assertEqual(domain.layer_capacity, offsets[-1])
                self.assertEqual(domain.total_capacity, z * offsets[-1])
                self.assertEqual(
                    domain.integer_interval,
                    (start, start + z * offsets[-1] - 1),
                )

    def test_monotonic_vertex_base_and_triangular_numbers(self):
        for x in range(1, 65):
            for y in range(1, 65):
                widths = TriangularGeometry(x, y).widths
                self.assertTrue(all(a <= b for a, b in zip(widths, widths[1:])))
                self.assertEqual(widths[-1], x)
                self.assertEqual(widths[0], x if y == 1 else 1)
        for side in range(1, 100):
            domain = TriangularGeometry(side, side)
            self.assertEqual(domain.widths, tuple(range(1, side + 1)))
            self.assertEqual(domain.layer_capacity, side * (side + 1) // 2)

    def test_bijection_round_trips_continuity_and_layer_separation(self):
        for x, y, z in ((1, 1, 1), (2, 5, 3), (5, 2, 3), (9, 9, 4)):
            domain = TriangularGeometry(x, y, z, start=-7)
            logical = []
            for cell in domain.iter_cells():
                logical.append((cell.layer, cell.row, cell.column))
                self.assertEqual(domain.logical_to_index(*logical[-1]), cell.index)
                self.assertEqual(domain.index_to_logical(cell.index), logical[-1])
                self.assertEqual(cell.integer, -7 + cell.index)
            self.assertEqual([c.index for c in domain.iter_cells()], list(range(domain.total_capacity)))
            self.assertEqual(len(logical), len(set(logical)))
            for layer in range(z):
                self.assertEqual(domain.logical_to_index(layer, 0, 0), layer * domain.layer_capacity)

    def test_exact_horizontal_symmetry(self):
        for x, y, _z, _start, widths, _offsets in self.VECTORS:
            domain = TriangularGeometry(x, y)
            for row, width in enumerate(widths):
                actual = [domain.horizontal_u2(row, c) for c in range(width)]
                self.assertEqual(actual, list(range(1 - width, width, 2)))
                self.assertEqual(actual, [-value for value in reversed(actual)])
                self.assertEqual(sum(actual), 0)

    def test_immutable_and_deterministic_identity(self):
        a = TriangularGeometry(7, 4, 2, 17)
        b = TriangularGeometry(7, 4, 2, 17)
        self.assertEqual(a, b)
        self.assertEqual(a.identity, b.identity)
        self.assertEqual(
            a.identity[:3],
            (GEOMETRY_SCHEMA, DISCRETIZATION, COORDINATE_CONVENTION),
        )
        with self.assertRaises(dataclasses.FrozenInstanceError):
            a.x = 8

    def test_invalid_dimensions_types_coordinates_and_indices(self):
        for args in ((0, 1), (1, 0), (-1, 2), (2, -1), (1, 1, 0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                TriangularGeometry(*args)
        for args in ((1.0, 2), (2, "3"), (True, 2), (2, 2, False)):
            with self.subTest(args=args), self.assertRaises(TypeError):
                TriangularGeometry(*args)
        domain = TriangularGeometry(4, 3, 2)
        for coordinates in ((-1, 0, 0), (2, 0, 0), (0, -1, 0), (0, 3, 0),
                            (0, 0, -1), (0, 0, 1)):
            with self.subTest(coordinates=coordinates), self.assertRaises(IndexError):
                domain.logical_to_index(*coordinates)
        for index in (-1, domain.total_capacity):
            with self.assertRaises(IndexError):
                domain.index_to_logical(index)
        with self.assertRaises(TypeError):
            domain.index_to_logical(1.0)
        with self.assertRaises(IndexError):
            triangular_row_width(4, 3, 3)

    def test_supported_numeric_boundaries(self):
        maximum_line = TriangularGeometry(sys.maxsize, 1, 1, INT64_MIN)
        self.assertEqual(maximum_line.layer_capacity, sys.maxsize)
        self.assertEqual(maximum_line.integer_interval[0], INT64_MIN)
        with self.assertRaises(OverflowError):
            TriangularGeometry(sys.maxsize, 1, 2)
        with self.assertRaises(OverflowError):
            TriangularGeometry(2, 1, 1, INT64_MAX)
        with self.assertRaises(OverflowError):
            TriangularGeometry(1, 1, 1, INT64_MIN - 1)
        with self.assertRaises(OverflowError):
            TriangularGeometry(sys.maxsize + 1, 1)

    def test_randomized_round_trip_without_global_rng_dependence(self):
        rng = random.Random(0x14C2026)
        for _ in range(2000):
            domain = TriangularGeometry(
                rng.randint(1, 200), rng.randint(1, 200), rng.randint(1, 10),
                rng.randint(-1000, 1000),
            )
            index = rng.randrange(domain.total_capacity)
            logical = domain.index_to_logical(index)
            self.assertEqual(domain.logical_to_index(*logical), index)


if __name__ == "__main__":
    unittest.main()
