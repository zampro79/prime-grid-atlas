import unittest
from unittest import mock

import numpy as np

from atlas_engine import GridConfig, build_scalar_field, build_volume
from memory_policy import MemoryBudgetExceeded
from number_theory import is_prime
from triangular_geometry import INT64_MAX, INT64_MIN, TriangularGeometry
from triangular_mapping import (
    SUPPORTED_ARITHMETIC_MODES,
    TriangularLinearMapping,
    classify_triangular,
)


class TriangularMappingTests(unittest.TestCase):
    def test_mapping_continuity_rows_layers_and_round_trips(self):
        for x, y, z, start in ((1, 1, 1, -2), (5, 1, 2, 10), (1, 5, 3, -2),
                               (5, 5, 2, 1), (5, 7, 2, 17), (7, 4, 3, 100)):
            mapping = TriangularLinearMapping(TriangularGeometry(x, y, z, start))
            expected = list(range(start, start + mapping.geometry.total_capacity))
            self.assertEqual(list(mapping.iter_integers()), expected)
            np.testing.assert_array_equal(mapping.materialize().ravel(), expected)
            for integer in expected:
                logical = mapping.integer_to_logical(integer)
                self.assertEqual(mapping.logical_to_integer(*logical), integer)
            for layer in range(z):
                layer_start = start + layer * mapping.geometry.layer_capacity
                np.testing.assert_array_equal(
                    mapping.layer_integers(layer),
                    np.arange(layer_start, layer_start + mapping.geometry.layer_capacity),
                )
                for row, width in enumerate(mapping.geometry.widths):
                    row_start = mapping.logical_to_integer(layer, row, 0)
                    np.testing.assert_array_equal(
                        mapping.row_integers(layer, row),
                        np.arange(row_start, row_start + width),
                    )

    def test_compact_shape_contains_no_fictitious_cells(self):
        mapping = TriangularLinearMapping(TriangularGeometry(3, 7, 4, 1))
        values = mapping.materialize()
        self.assertEqual(values.shape, (4, mapping.geometry.layer_capacity))
        self.assertEqual(values.size, mapping.geometry.total_capacity)
        self.assertNotEqual(values.size, 3 * 7 * 4)
        self.assertEqual(len(set(values.ravel())), values.size)

    def test_first_last_boundaries_and_invalid_integer_access(self):
        mapping = TriangularLinearMapping(TriangularGeometry(5, 5, 3, -10))
        start, end = mapping.integer_interval
        self.assertEqual(mapping.integer_to_logical(start), (0, 0, 0))
        self.assertEqual(mapping.integer_to_logical(end), (2, 4, 4))
        for value in (start - 1, end + 1):
            with self.assertRaises(IndexError):
                mapping.integer_to_logical(value)
        with self.assertRaises(TypeError):
            mapping.integer_to_logical(1.5)
        with self.assertRaises(IndexError):
            mapping.layer_integers(3)

    def test_unsupported_placements_and_modes_are_explicit(self):
        geometry = TriangularGeometry(5, 4)
        for placement in (
            "Spiral inward", "Spiral outward (Ulam)", "Boustrophedon",
            "Hilbert curve", "Morton Z-order", "Diagonal zigzag",
            "Corner expanding rings", "Concentric rings", "Radial spokes",
            "Prime modulus weave", "Seeded random", "Bit reversal", "3D helix",
        ):
            with self.subTest(placement=placement), self.assertRaises(ValueError):
                TriangularLinearMapping(geometry, placement)
        mapping = TriangularLinearMapping(geometry)
        with self.assertRaises(ValueError):
            classify_triangular(mapping, "Missing mode")
        with self.assertRaises(TypeError):
            TriangularLinearMapping(object())

    def test_prime_classification_matches_independent_trial_division(self):
        for x, y, z, start in ((1, 1, 1, 0), (5, 5, 3, 1), (17, 64, 3, 1000),
                               (65, 17, 3, 997)):
            mapping = TriangularLinearMapping(TriangularGeometry(x, y, z, start))
            result = classify_triangular(mapping, "Primes")
            expected = np.fromiter(
                (is_prime(value) for value in mapping.iter_integers()),
                bool,
                mapping.geometry.total_capacity,
            ).reshape(result.selected.shape)
            np.testing.assert_array_equal(result.selected, expected)
            self.assertEqual(result.numbers.shape, (z, mapping.geometry.layer_capacity))

    def test_all_supported_modes_match_rectangular_engine_on_same_interval(self):
        triangular = TriangularLinearMapping(TriangularGeometry(5, 5, 2, -5))
        total = triangular.geometry.total_capacity
        for mode in SUPPORTED_ARITHMETIC_MODES:
            with self.subTest(mode=mode):
                actual = classify_triangular(triangular, mode, 7)
                rectangular = GridConfig(total, 1, 1, mode, 7, "Linear", -5)
                numbers, selected = build_volume(rectangular)
                np.testing.assert_array_equal(actual.numbers.ravel(), numbers.ravel())
                np.testing.assert_array_equal(actual.selected.ravel(), selected.ravel())
                expected_scalar = build_scalar_field(rectangular)
                if expected_scalar is None:
                    self.assertIsNone(actual.scalar_values)
                else:
                    np.testing.assert_array_equal(
                        actual.scalar_values.ravel(), expected_scalar.ravel()
                    )

    def test_family_overflow_is_rejected_before_materialization(self):
        cases = (
            (TriangularGeometry(3, 1, 1, INT64_MAX - 2), "Twin primes"),
            (TriangularGeometry(1, 1, 1, (INT64_MAX - 1) // 2 + 1),
             "Sophie Germain primes"),
            (TriangularGeometry(1, 1, 1, INT64_MIN), "Safe primes"),
        )
        for geometry, mode in cases:
            with self.subTest(mode=mode), mock.patch.object(
                TriangularLinearMapping, "materialize"
            ) as materialize, self.assertRaises(OverflowError):
                classify_triangular(TriangularLinearMapping(geometry), mode)
            materialize.assert_not_called()

    def test_memory_rejection_precedes_materialization(self):
        mapping = TriangularLinearMapping(TriangularGeometry(11, 10, 2))
        with mock.patch("triangular_mapping.require_memory", side_effect=MemoryBudgetExceeded(
            mock.Mock(additional_peak=1, total_peak=1, dominant_components=lambda: (),
                      confidence="test"),
            mock.Mock(bytes=0, source="test"),
        )), mock.patch.object(TriangularLinearMapping, "materialize") as materialize:
            with self.assertRaises(MemoryBudgetExceeded):
                classify_triangular(mapping)
            materialize.assert_not_called()

    def test_reproducible_identity_and_iteration(self):
        first = TriangularLinearMapping(TriangularGeometry(7, 4, 2, 17))
        second = TriangularLinearMapping(TriangularGeometry(7, 4, 2, 17))
        self.assertEqual(first.identity, second.identity)
        self.assertEqual(list(first.iter_integers()), list(second.iter_integers()))


if __name__ == "__main__":
    unittest.main()
