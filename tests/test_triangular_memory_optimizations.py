import os
import unittest
import weakref
from unittest import mock

import numpy as np

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from memory_policy import MemoryBudgetExceeded, require_memory
from triangular_geometry import TriangularGeometry, INT64_MIN, INT64_MAX
from triangular_mapping import TriangularLinearMapping, SUPPORTED_ARITHMETIC_MODES
from triangular_layers import TriangularLayers
from atlas_engine import GridConfig, projection
from qt_app import TriangularCellDetails


class TriangularMemoryTests(unittest.TestCase):
    def test_mapping_boundary_rejects_before_temporary_allocation(self):
        m = TriangularLinearMapping(TriangularGeometry(5, 3, 2, -5))
        for fn, count in [(m.materialize, 18), (lambda: m.layer_integers(1), 9),
                          (lambda: m.row_integers(1, 2), 5)]:
            for budget in [8 * count, 16 * count - 1]:
                with mock.patch('triangular_mapping.require_memory',
                                side_effect=lambda e: require_memory(e, budget=budget)), \
                        mock.patch('triangular_mapping.np.arange') as allocate:
                    with self.assertRaises(MemoryBudgetExceeded):
                        fn()
                    allocate.assert_not_called()
            with mock.patch('triangular_mapping.require_memory',
                            side_effect=lambda e: require_memory(e, budget=16 * count)):
                self.assertEqual(fn().size, count)

    def test_mapping_exact_endpoints(self):
        for start in [INT64_MIN, -10, 1, INT64_MAX - 8]:
            m = TriangularLinearMapping(TriangularGeometry(5, 3, 1, start))
            self.assertEqual(m.materialize().ravel().tolist(), list(range(start, start + 9)))
            np.testing.assert_array_equal(m.layer_integers(0), m.materialize()[0])

    def test_xz_all_modes_rows_and_degenerate_domains(self):
        for x, y, z in [(1, 1, 1), (1, 5, 3), (7, 1, 2), (5, 7, 3)]:
            layers = TriangularLayers(TriangularLinearMapping(TriangularGeometry(x, y, z, -3)))
            for mode in SUPPORTED_ARITHMETIC_MODES:
                for row in range(y):
                    section = layers.xz_section(row, mode, 6)
                    a, b = layers.geometry.row_offsets[row:row + 2]
                    for k in range(z):
                        full = layers.classify_layer(k, mode, 6)
                        np.testing.assert_array_equal(section.numbers[k], full.numbers[0, a:b])
                        np.testing.assert_array_equal(section.selected[k], full.selected[0, a:b])
                        if full.scalar_values is None:
                            self.assertIsNone(section.scalar_values)
                        else:
                            np.testing.assert_array_equal(section.scalar_values[k], full.scalar_values[0, a:b])
                    self.assertTrue(section.valid_mask.all())

    def test_xz_does_not_retain_previous_scalar_layers(self):
        import triangular_layers as module
        real = module.classify_triangular
        for mode in ['Residues modulo N', 'GCD with N', 'Divisor count τ(n)', 'Möbius μ(n)']:
            refs = []
            def watched(*args, **kwargs):
                self.assertTrue(all(r() is None for r in refs))
                result = real(*args, **kwargs)
                root = result.scalar_values
                while isinstance(root.base, np.ndarray):
                    root = root.base
                refs.append(weakref.ref(root))
                return result
            layers = TriangularLayers(TriangularLinearMapping(TriangularGeometry(19, 10, 8)))
            with mock.patch('triangular_layers.classify_triangular', watched):
                section = layers.xz_section(0, mode, 6)
            self.assertTrue(all(r() is None for r in refs))
            self.assertEqual(section.scalar_values.shape, (8, 1))

    def test_xz_composed_output_and_layer_budget_before_outputs(self):
        layers = TriangularLayers(TriangularLinearMapping(TriangularGeometry(19, 10, 8)))
        peak = 8 * 18 + 16 + 100 * 25
        with mock.patch('triangular_layers.require_memory',
                        side_effect=lambda e: require_memory(e, budget=peak - 1)), \
                mock.patch('triangular_layers.np.empty') as allocate:
            with self.assertRaises(MemoryBudgetExceeded):
                layers.xz_section(0, 'Residues modulo N', 6)
            allocate.assert_not_called()
        with mock.patch('triangular_layers.require_memory',
                        side_effect=lambda e: require_memory(e, budget=peak)):
            self.assertEqual(layers.xz_section(0, 'Residues modulo N', 6).numbers.shape, (8, 1))

    def test_lazy_tooltip_exact_text_all_modes_xy_xz(self):
        for mode in SUPPORTED_ARITHMETIC_MODES:
            cfg = GridConfig(5, 3, 3, mode, 6, start=-3, geometry='Triangular')
            for plane, overlay, depth in [('XY', False, 1), ('XY', True, 2), ('XZ', False, 2)]:
                data = projection(cfg, plane, depth, overlay)
                provider = TriangularCellDetails(data, 5, 3, plane)
                self.assertIs(provider.data, data)
                self.assertFalse(hasattr(provider, '__dict__'))
                for r in range(data['proj_y']):
                    columns = np.flatnonzero(data['valid_mask'][r])
                    for c in range(data['proj_x']):
                        if c not in columns:
                            self.assertIsNone(provider(r, c)); continue
                        local = int(np.count_nonzero(columns < c)) if plane == 'XY' else int(data['columns'][c])
                        u2 = 2 * local - len(columns) + 1 if plane == 'XY' else int(data['u2'][c])
                        k = data['depth'] if plane == 'XY' else r
                        expected = (f"row {data.get('logical_row', r)} | local column {local} | "
                                    f"u2 {u2} | layer {k} | integer {int(data['numbers'][r,c])} | "
                                    f"selected {bool(data['selected'][r,c])} | hits {int(data['hits'][r,c])} | "
                                    f"frequency {float(data['hits'][r,c])/max(1,data['visible_depth']):.6f}")
                        self.assertEqual(provider(r, c), expected)
                self.assertIsNone(provider(-1, 0))
                self.assertIsNone(provider(0, data['proj_x']))


class TriangularTooltipGuiTests(unittest.TestCase):
    def test_lazy_publication_and_invalid_generation_release(self):
        from PySide6.QtWidgets import QApplication
        from qt_app import MainWindow
        app = QApplication.instance() or QApplication([]); w = MainWindow()
        try:
            w.set_dims(5, 3, 3); w.geometry.setCurrentText('Triangular'); w.timer.stop()
            with mock.patch.object(TriangularCellDetails, '__call__', side_effect=AssertionError('eager tooltip')):
                w.render()
            old = weakref.ref(w.current_data['numbers'])
            w.x_spin.setValue(6)
            self.assertIsNone(w.image_view.cell_details)
            self.assertIsNone(w.current_data)
            self.assertIsNone(old())
            w.x_spin.setValue(5); w.start_spin.setValue(37); w.timer.stop(); w.render()
            self.assertIn('integer 37', w.image_view.cell_detail_at(0, 2))
            w.geometry.setCurrentText('Rectangular'); w.timer.stop(); w.render()
            self.assertIsNone(w.image_view.cell_details)
        finally:
            w.timer.stop(); w.close(); app.processEvents()

    def test_transformed_mouse_hit_and_outside_cell(self):
        from PySide6.QtWidgets import QApplication
        from PySide6.QtCore import QEvent, QPointF, Qt
        from PySide6.QtGui import QMouseEvent
        from qt_app import MainWindow
        app = QApplication.instance() or QApplication([]); w = MainWindow()
        try:
            w.set_dims(5, 3, 2); w.geometry.setCurrentText('Triangular'); w.timer.stop(); w.show(); app.processEvents(); w.timer.stop(); w.render()
            view = w.image_view
            view.scale(1.7, 1.7); view.translate(0.4, -0.2)
            for scene, expected in [(QPointF(2.5, 0.5), view.cell_detail_at(0, 2)),
                                    (QPointF(-0.25, 2.5), ''), (QPointF(0.5, 0.5), '')]:
                point = QPointF(view.mapFromScene(scene))
                event = QMouseEvent(QEvent.Type.MouseMove, point, point,
                                    Qt.MouseButton.NoButton, Qt.MouseButton.NoButton,
                                    Qt.KeyboardModifier.NoModifier)
                view.mouseMoveEvent(event)
                self.assertEqual(view.viewport().toolTip(), expected)
        finally:
            w.timer.stop(); w.close(); app.processEvents()
