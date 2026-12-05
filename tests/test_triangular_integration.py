import os
import unittest
from unittest import mock

import numpy as np

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from atlas_engine import (
    GridConfig,
    PLACEMENTS,
    TRIANGULAR_CAPABILITIES,
    build_volume,
    grid_config_dict,
    grid_config_from_dict,
    overlay_metrics,
    placement_geometry_metrics,
    projection,
)
from triangular_geometry import TriangularGeometry
from triangular_mapping import SUPPORTED_ARITHMETIC_MODES

try:
    from PySide6.QtWidgets import QApplication
    import qt_app
    HAS_QT = True
except ImportError:
    HAS_QT = False


class TriangularApplicationEngineTests(unittest.TestCase):
    def test_rectangular_default_legacy_configuration_and_identity(self):
        default = GridConfig()
        legacy = grid_config_from_dict({"x": 3, "y": 2, "z": 2, "start": 5})
        self.assertEqual(default.geometry, "Rectangular")
        self.assertEqual(legacy.geometry, "Rectangular")
        self.assertEqual(projection(legacy)["numbers"].shape, (2, 3))
        triangular = GridConfig(3, 2, 2, start=5, geometry="Triangular")
        self.assertEqual(grid_config_dict(triangular)["geometry"], "Triangular")
        self.assertEqual(grid_config_from_dict(grid_config_dict(triangular)), triangular)

    def test_invalid_geometry_placement_and_rectangular_entry_points_reject(self):
        with self.assertRaisesRegex(ValueError, "Unsupported geometry"):
            GridConfig(geometry="Hexagonal")
        with self.assertRaisesRegex(ValueError, "only Linear"):
            GridConfig(placement="Seeded random", geometry="Triangular")
        triangular = GridConfig(x=9, geometry="Triangular")
        with self.assertRaisesRegex(ValueError, "rectangular-only"):
            build_volume(triangular)
        with self.assertRaisesRegex(ValueError, "not validated"):
            overlay_metrics(triangular)
        with self.assertRaisesRegex(ValueError, "not supported"):
            placement_geometry_metrics(triangular)

    def test_xy_dispatch_all_modes_masks_accumulation_and_frequencies(self):
        geometry = TriangularGeometry(5, 7, 3, 11)
        for mode in SUPPORTED_ARITHMETIC_MODES:
            with self.subTest(mode=mode):
                config = GridConfig(
                    5, 7, 3, mode, 6, "Linear", 11, 7, "Triangular"
                )
                layer = projection(config, "XY", 1, False)
                accumulation = projection(config, "XY", 2, True)
                self.assertEqual(layer["geometry"], "Triangular")
                self.assertEqual(layer["numbers"].shape, (7, 5))
                self.assertEqual(int(layer["valid_mask"].sum()), geometry.layer_capacity)
                self.assertTrue(np.all(layer["numbers"][~layer["valid_mask"]] == 0))
                self.assertTrue(np.all(accumulation["hits"] >= 0))
                self.assertTrue(np.all(accumulation["hits"] <= 3))
                self.assertEqual(accumulation["visible_depth"], 3)
                np.testing.assert_allclose(
                    accumulation["hits"] / accumulation["visible_depth"],
                    accumulation["hits"].astype(float) / 3,
                )

    def test_xz_fixed_row_degenerate_domains_and_unsupported_yz(self):
        for x, y in ((1, 1), (1, 5), (7, 1), (3, 8), (9, 3)):
            config = GridConfig(x, y, 4, start=-3, geometry="Triangular")
            data = projection(config, "XZ", y // 2, False)
            self.assertEqual(data["logical_row"], y // 2)
            self.assertTrue(data["valid_mask"].all())
            self.assertEqual(data["numbers"].shape[0], 4)
            np.testing.assert_array_equal(
                np.diff(data["numbers"], axis=0),
                TriangularGeometry(x, y, 4, -3).layer_capacity,
            )
        with self.assertRaisesRegex(ValueError, "not supported"):
            projection(GridConfig(x=9, geometry="Triangular"), "YZ")
        with self.assertRaisesRegex(ValueError, "fixed-row"):
            projection(GridConfig(x=9, geometry="Triangular"), "XZ", overlay=True)

    def test_capability_matrix_and_cache_identity_are_geometry_specific(self):
        self.assertEqual(TRIANGULAR_CAPABILITIES["placements"], ("Linear",))
        self.assertEqual(TRIANGULAR_CAPABILITIES["planes"], ("XY", "XZ"))
        self.assertEqual(TRIANGULAR_CAPABILITIES["backend"], "CPU")
        self.assertFalse(TRIANGULAR_CAPABILITIES["fft"])
        rectangular = GridConfig(3, 3, 2)
        triangular = GridConfig(3, 3, 2, geometry="Triangular")
        before = projection(rectangular)["numbers"].copy()
        projection(triangular)
        np.testing.assert_array_equal(projection(rectangular)["numbers"], before)

    def test_triangular_memory_rejection_propagates_before_results(self):
        from memory_policy import BudgetInfo, MemoryBudgetExceeded, MemoryEstimate

        rejection = MemoryBudgetExceeded(
            MemoryEstimate("triangular test", temporary=2),
            BudgetInfo(1, "test", "test"),
        )
        with mock.patch("triangular_layers.require_memory", side_effect=rejection):
            with self.assertRaises(MemoryBudgetExceeded):
                projection(GridConfig(11, 10, 2, geometry="Triangular"))


@unittest.skipUnless(HAS_QT, "PySide6 is needed for GUI integration")
class TriangularGuiIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.window = qt_app.MainWindow()
        self.window.x_spin.setValue(9)
        self.window.timer.stop()

    def tearDown(self):
        self.window.close()
        self.app.processEvents()

    def test_geometry_transitions_controls_capacity_and_result_invalidation(self):
        w = self.window
        w.render()
        self.assertEqual(w.config().geometry, "Rectangular")
        self.assertIsNotNone(w.current_data)
        w.geometry.setCurrentText("Triangular")
        w.timer.stop()
        self.assertEqual(w.config().geometry, "Triangular")
        self.assertIsNone(w.current_data)
        self.assertEqual([w.placement.itemText(i) for i in range(w.placement.count())], ["Linear"])
        self.assertEqual([w.plane.itemText(i) for i in range(w.plane.count())], ["XY", "XZ"])
        self.assertIn("Valid cells", w.capacity_label.text())
        self.assertFalse(w.geometry_3d.isEnabled())
        worker = mock.Mock()
        thread = mock.Mock()
        thread.isRunning.return_value = True
        scan = qt_app.ModuleScanTab(w)
        generation = qt_app._ScanGeneration(worker, thread)
        scan.worker, scan.thread, scan._scan_generation = worker, thread, generation
        w.scan_tab = scan
        try:
            with mock.patch.object(scan, "cancel_scan", wraps=scan.cancel_scan) as cancel_scan:
                w.geometry.setCurrentText("Rectangular")
                w.geometry.setCurrentText("Triangular")
                cancel_scan.assert_called_once_with()
            worker.cancel.assert_called_once_with()
            self.assertTrue(generation.cancel_requested)
            self.assertIs(scan.worker, worker)
            self.assertIs(scan.thread, thread)
            w.geometry.setCurrentText("Rectangular")
            w.timer.stop()
            self.assertEqual(w.placement.count(), len(PLACEMENTS))
            self.assertEqual(w.plane.count(), 3)
        finally:
            scan.worker = scan.thread = scan._scan_generation = None
            w.scan_tab = None

    def test_triangular_render_layer_accumulation_xz_mask_and_backend(self):
        w = self.window
        w.set_dims(5, 7, 3)
        w.geometry.setCurrentText("Triangular")
        w.timer.stop()
        w.level.setValue(1)
        w.overlay.setChecked(False)
        w.render()
        self.assertEqual(w.current_data["numbers"].shape, (7, 5))
        self.assertEqual(int(w.current_data["valid_mask"].sum()), 21)
        self.assertEqual(len(w.image_view._text_items), 21)
        invalid = tuple(np.argwhere(~w.current_data["valid_mask"])[0])
        valid = tuple(np.argwhere(w.current_data["valid_mask"])[0])
        self.assertIsNone(w.image_view.cell_detail_at(*invalid))
        detail = w.image_view.cell_detail_at(*valid)
        self.assertIn("local column", detail)
        self.assertIn("frequency", detail)
        w.overlay.setChecked(True)
        w.render()
        self.assertEqual(w.current_data["visible_depth"], 2)
        w.plane.setCurrentText("XZ")
        w.timer.stop()
        w.render()
        self.assertEqual(w.current_data["logical_row"], w.level.value())
        self.assertFalse(w.overlay.isEnabled())
        w.backend.setCurrentText("GPU")
        self.assertEqual(w.backend.currentText(), "CPU")

    def test_unsupported_actions_are_blocked_and_geometry_is_in_provenance(self):
        w = self.window
        w.geometry.setCurrentText("Triangular")
        w.timer.stop()
        with mock.patch.object(qt_app.QMessageBox, "information") as information:
            w.show_fft()
            w.show_3d()
            w.open_scan()
            w.open_placement_comparison()
        self.assertEqual(information.call_count, 4)
        record = qt_app._grid_configuration(w.config(), "XY", 0, False)
        self.assertEqual(record["grid"]["geometry"], "Triangular")

    def test_incompatible_placement_requires_explicit_linear_selection(self):
        w = self.window
        w.placement.setCurrentText("Seeded random")
        with mock.patch.object(qt_app.QMessageBox, "information"):
            w.geometry.setCurrentText("Triangular")
        self.assertEqual(w.geometry.currentText(), "Rectangular")
        w.placement.setCurrentText("Linear")
        w.geometry.setCurrentText("Triangular")
        self.assertEqual(w.geometry.currentText(), "Triangular")


if __name__ == "__main__":
    unittest.main()
