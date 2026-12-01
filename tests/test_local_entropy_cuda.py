"""Local Shannon entropy: zero terms, independent windows and real CUDA."""
from unittest.mock import patch

import numpy as np

import compute_backend as cb
import metrics
from scientific_reference import ScientificCase, local_entropy


class LocalEntropyCompatibilityTests(ScientificCase):
    def test_sparse_histograms_with_strict_floating_point_errors(self):
        fields = [np.zeros((3, 5)), np.ones((1, 1)),
                  np.eye(5), np.arange(12).reshape(3, 4) % 3]
        for field in fields:
            for bins in (2, 8, 17):
                with self.subTest(shape=field.shape, bins=bins):
                    with np.errstate(divide="raise", invalid="raise"):
                        actual = metrics.local_entropy_grid(
                            field, field.shape[1], field.shape[0], bins)
                    self.assertTrue(np.isfinite(actual).all())
                    np.testing.assert_allclose(
                        actual, local_entropy(field, bins).ravel(),
                        rtol=0, atol=1e-14)

    def test_uniform_window_and_replicated_edges(self):
        field = np.arange(9).reshape(3, 3)
        actual = metrics.local_entropy_grid(field, 3, 3, 9).reshape(3, 3)
        self.assertAlmostEqual(actual[1, 1], np.log2(9), places=14)
        self.assertLess(actual[0, 0], actual[1, 1])
        np.testing.assert_allclose(actual, local_entropy(field, 9),
                                   rtol=0, atol=1e-14)

    def test_degenerate_shapes_dtype_and_zero_entropy(self):
        for shape in ((1, 1), (1, 9), (7, 1), (3, 5)):
            actual = metrics.local_entropy_grid(
                np.full(shape, -7.0), shape[1], shape[0], 8)
            self.assertEqual(actual.shape, (shape[0] * shape[1],))
            self.assertEqual(actual.dtype, np.dtype("float64"))
            np.testing.assert_array_equal(actual, np.zeros(actual.shape))

    def test_representative_fields_preserve_input_and_error_policy(self):
        field = np.random.default_rng(303).integers(-17, 24, (17, 19))
        saved = field.copy()
        policy = np.geterr().copy()
        for bins in (3, 7, 16):
            actual = metrics.local_entropy_grid(field, 19, 17, bins)
            np.testing.assert_allclose(actual, local_entropy(field, bins).ravel(),
                                       rtol=0, atol=1e-14)
        np.testing.assert_array_equal(field, saved)
        self.assertEqual(np.geterr(), policy)


class LocalEntropyHardwareTests(ScientificCase):
    def setUp(self):
        super().setUp()
        # As in the original hardware test, discover afresh after intentional
        # failure-injection tests; never replace the actual availability probe.
        cb._gpu_checked = False
        self.cp = cb.gpu_module()
        if self.cp is None:
            self.skipTest("CUDA unavailable: " + cb.backend_error())
        cb.configure_backend("GPU")

    def check_gpu(self, field, bins):
        transferred = []
        original = metrics.to_numpy

        def observe(value):
            self.assertIsInstance(value, self.cp.ndarray)
            transferred.append((value.shape, str(value.dtype)))
            return original(value)

        with patch.object(metrics, "to_numpy", side_effect=observe), \
             patch.object(metrics, "disable_gpu", wraps=metrics.disable_gpu) as fallback:
            actual = metrics.local_entropy_grid(
                field, field.shape[1], field.shape[0], bins)
            self.cp.cuda.Stream.null.synchronize()
        fallback.assert_not_called()
        self.assertEqual(len(transferred), 1)
        self.assertTrue(cb.should_use_gpu(field.size), cb.backend_error())
        self.assertIs(cb.gpu_module(), self.cp)
        self.assertTrue(np.isfinite(actual).all())
        np.testing.assert_allclose(actual, local_entropy(field, bins).ravel(),
                                   rtol=1e-12, atol=1e-12)

    def test_real_gpu_zero_and_nonuniform_histograms_without_fallback(self):
        for field in (np.zeros((3, 5)), np.arange(12).reshape(3, 4) % 3,
                      np.eye(5), np.arange(9).reshape(3, 3)):
            for bins in (2, 8, 17):
                with self.subTest(shape=field.shape, bins=bins):
                    self.check_gpu(field, bins)

    def test_real_gpu_thin_shapes_and_representative_field(self):
        for field in (np.full((1, 1), -3.0), np.arange(9).reshape(1, 9),
                      np.arange(7).reshape(7, 1),
                      np.random.default_rng(303).integers(-17, 24, (17, 19))):
            self.check_gpu(field, 7)
