import math
import unittest
from unittest import mock

import numpy as np

from memory_policy import MemoryBudgetExceeded
from triangular_geometry import TriangularGeometry
from triangular_layers import TriangularLayers
from triangular_mapping import (
    SUPPORTED_ARITHMETIC_MODES,
    TriangularLinearMapping,
    classify_triangular,
)


class TriangularLayersTests(unittest.TestCase):
    def layers(self, x=5, y=5, z=4, start=1):
        return TriangularLayers(
            TriangularLinearMapping(TriangularGeometry(x, y, z, start))
        )

    def test_layer_access_intervals_values_coordinates_and_iteration(self):
        layers = self.layers(4, 7, 3, 17)
        n = layers.geometry.layer_capacity
        views = list(layers.iter_layers())
        self.assertEqual([view.layer for view in views], [0, 1, 2])
        for layer, view in enumerate(views):
            start = 17 + layer * n
            self.assertEqual(view.integer_interval, (start, start + n - 1))
            np.testing.assert_array_equal(view.integers(), np.arange(start, start + n))
            cells = list(view.iter_cells())
            self.assertEqual(len(cells), n)
            self.assertEqual(cells[0].layer, layer)
            self.assertEqual([cell.integer for cell in cells], list(range(start, start + n)))
        for invalid in (-1, 3, 1.5):
            with self.subTest(invalid=invalid), self.assertRaises((IndexError, TypeError)):
                layers.layer(invalid)

    def test_all_modes_strategies_conservation_frequency_and_additivity(self):
        for x, y in ((1, 5), (5, 1), (5, 5), (3, 8), (8, 3)):
            layers = self.layers(x, y, 5, -5)
            classified = None
            for mode in SUPPORTED_ARITHMETIC_MODES:
                with self.subTest(x=x, y=y, mode=mode):
                    full = classify_triangular(layers.mapping, mode, 7)
                    expected_hits = full.selected.sum(axis=0, dtype=np.int64)
                    results = [
                        layers.accumulate_xy(mode, 7, strategy="streaming"),
                        layers.accumulate_xy(mode, 7, strategy="blocked", block_layers=2),
                        layers.accumulate_xy(mode, 7, strategy="integral"),
                    ]
                    for result in results:
                        np.testing.assert_array_equal(result.hits, expected_hits)
                        np.testing.assert_allclose(result.frequencies, expected_hits / 5)
                        self.assertEqual(result.total_selected, int(full.selected.sum()))
                        self.assertEqual(int(result.layer_counts.sum()), result.total_selected)
                        self.assertEqual(int(result.row_counts.sum()), result.total_selected)
                        self.assertAlmostEqual(
                            result.global_density,
                            result.total_selected / layers.geometry.total_capacity,
                        )
                        self.assertTrue(np.all((result.hits >= 0) & (result.hits <= 5)))
                    left = layers.accumulate_xy(mode, 7, layer_start=0, layer_stop=2)
                    right = layers.accumulate_xy(mode, 7, layer_start=2, layer_stop=5)
                    np.testing.assert_array_equal(left.hits + right.hits, expected_hits)

    def test_z_one_hits_equal_single_layer_selection(self):
        layers = self.layers(7, 4, 1, 0)
        for mode in SUPPORTED_ARITHMETIC_MODES:
            classified = classify_triangular(layers.mapping, mode, 5)
            accumulated = layers.accumulate_xy(mode, 5)
            np.testing.assert_array_equal(accumulated.hits, classified.selected[0].astype(np.int64))
            np.testing.assert_array_equal(accumulated.frequencies, accumulated.hits.astype(float))

    def test_xz_fixed_logical_row_contract_and_scalar_fields(self):
        layers = self.layers(4, 7, 3, 17)
        for row in (0, 3, 6):
            for mode in ("Primes", "Residues modulo N", "Möbius μ(n)"):
                section = layers.xz_section(row, mode, 5)
                width = layers.geometry.widths[row]
                self.assertEqual(section.numbers.shape, (3, width))
                self.assertEqual(section.selected.shape, (3, width))
                self.assertTrue(section.valid_mask.all())
                np.testing.assert_array_equal(section.columns, np.arange(width))
                np.testing.assert_array_equal(section.u2, np.arange(1 - width, width, 2))
                for layer in range(3):
                    expected = layers.classify_layer(layer, mode, 5)
                    begin = layers.geometry.row_offsets[row]
                    end = layers.geometry.row_offsets[row + 1]
                    np.testing.assert_array_equal(section.numbers[layer], expected.numbers[0, begin:end])
                self.assertAlmostEqual(section.density, section.total_selected / (3 * width))
                self.assertEqual(section.scalar_values is not None, mode != "Primes")
        with self.assertRaises(IndexError):
            layers.xz_section(7)

    def test_yz_and_invalid_accumulations_are_explicitly_rejected(self):
        layers = self.layers()
        with self.assertRaises(NotImplementedError):
            layers.yz_section(0)
        for kwargs in (
            {"strategy": "missing"}, {"block_layers": 0},
            {"layer_start": -1}, {"layer_start": 2, "layer_stop": 2},
            {"layer_stop": 6}, {"mode": "Missing mode"},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises((ValueError, IndexError)):
                layers.accumulate_xy(**kwargs)

    def test_masked_canvas_preserves_valid_cells_and_excludes_padding(self):
        layers = self.layers(4, 7, 2, 1)
        compact = np.arange(2 * layers.geometry.layer_capacity).reshape(
            2, layers.geometry.layer_capacity
        )
        result = layers.to_canvas(compact, fill_value=-1)
        self.assertEqual(result.values.shape, (2, 7, 7))
        self.assertEqual(result.valid_mask.shape, result.values.shape)
        self.assertEqual(int(result.valid_mask.sum()), compact.size)
        np.testing.assert_array_equal(result.values[result.valid_mask], compact.ravel())
        self.assertTrue(np.all(result.values[~result.valid_mask] == -1))
        with self.assertRaises(ValueError):
            layers.to_canvas(np.zeros(layers.geometry.layer_capacity + 1))

    def test_z_columns_are_arithmetic_progressions_and_gcd_exception_rule(self):
        layers = self.layers(6, 5, 8, 1)
        n = layers.geometry.layer_capacity
        primes = layers.accumulate_xy("Primes")
        for planar, hit_count in enumerate(primes.hits):
            values = [layers.geometry.start + planar + layer * n for layer in range(8)]
            self.assertTrue(all(b - a == n for a, b in zip(values, values[1:])))
            divisor = math.gcd(abs(values[0]), n)
            if divisor > 1:
                expected_exceptions = sum(value == divisor and self._trial_prime(divisor) for value in values)
                self.assertEqual(int(hit_count), expected_exceptions)

    @staticmethod
    def _trial_prime(value):
        if value < 2:
            return False
        return all(value % divisor for divisor in range(2, math.isqrt(value) + 1))

    def test_memory_rejection_precedes_output_and_canvas_allocations(self):
        layers = self.layers(10, 10, 3, 1)
        rejection = MemoryBudgetExceeded(
            mock.Mock(additional_peak=1, total_peak=1, dominant_components=lambda: (), confidence="test"),
            mock.Mock(bytes=0, source="test"),
        )
        with mock.patch("triangular_layers.require_memory", side_effect=rejection), \
             mock.patch("triangular_layers.np.zeros") as zeros:
            with self.assertRaises(MemoryBudgetExceeded):
                layers.accumulate_xy()
            zeros.assert_not_called()
        with mock.patch("triangular_layers.require_memory", side_effect=rejection), \
             mock.patch("triangular_layers.np.full") as full:
            with self.assertRaises(MemoryBudgetExceeded):
                layers.to_canvas(np.zeros(layers.geometry.layer_capacity))
            full.assert_not_called()


if __name__ == "__main__":
    unittest.main()
