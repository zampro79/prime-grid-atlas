"""PAL03-C: presentation identity and precise plotting-dependency regression."""
import importlib.util
import math
import os
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch
import numpy as np
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
from PySide6.QtWidgets import QApplication,QFileDialog,QMessageBox
import qt_app as q
from app_config import get_config,set_config,reset_config
from atlas_engine import projection,clear_volume_cache
from number_theory import PALINDROMIC_MODES


class DependencyTests(unittest.TestCase):
    def test_only_matplotlib_missing_is_classified_as_matplotlib_unavailable(self):
        missing=ModuleNotFoundError("no plotting package",name='matplotlib')
        with patch.object(q.importlib,'import_module',side_effect=missing):
            with self.assertRaises(q.MatplotlibUnavailable):q._matplotlib_component('matplotlib.pyplot')
        unrelated=ModuleNotFoundError("transitive dependency",name='unrelated_dependency')
        with patch.object(q.importlib,'import_module',side_effect=unrelated):
            with self.assertRaises(ModuleNotFoundError) as caught:q._matplotlib_component('matplotlib.pyplot')
        self.assertIs(caught.exception,unrelated)


class CorrectiveGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])

    def setUp(self):
        reset_config();clear_volume_cache();self.w=q.MainWindow();self.w.set_dims(5,3,3)
        self.w.backend.setCurrentText('CPU');self.w.timer.stop()

    def tearDown(self):
        self.w.timer.stop();self.w.close();self.app.processEvents();reset_config();clear_volume_cache()

    def assert_neutral(self):
        w=self.w
        self.assertIsNone(w.current_data);self.assertIsNone(w.current_image)
        self.assertIsNone(w._render_provenance);self.assertIsNone(w._result_identity)
        self.assertTrue(w.image_view._item.pixmap().isNull())
        self.assertIsNone(w.image_view.cell_details);self.assertIsNone(w.image_view.numbers)
        self.assertEqual(w.scientific_metrics_label.text(),'')
        self.assertFalse(any(b.isEnabled() for b in w.configuration_actions if b.text() in ('Save PNG','Save FFT')))
        with patch.object(QFileDialog,'getSaveFileName') as chooser:
            w.save_png();w.save_fft()
        chooser.assert_not_called()

    def test_real_absent_dependency_view_export_and_recovery(self):
        if importlib.util.find_spec('matplotlib') is not None:self.skipTest('Absent-package integration requires absent Matplotlib')
        w=self.w;w.set_mode('Palindromic Numbers');w.timer.stop();w.render();original=w.current_data
        with patch.object(QFileDialog,'getSaveFileName') as chooser,patch.object(QMessageBox,'information') as message:
            w.save_fft()
        chooser.assert_not_called();message.assert_called_once()
        self.assertIs(w.current_data,original)
        w.view_mode.setCurrentText('FFT 2D');w.timer.stop();w.render()
        self.assertIn('Matplotlib',w.statusBar().currentMessage());self.assert_neutral()
        w.view_mode.setCurrentText('Classic');w.timer.stop();w.render()
        self.assertTrue(w._has_current_result());self.assertIsNotNone(w.current_data)
        with tempfile.TemporaryDirectory() as d:
            png=Path(d)/'normal.png'
            with patch.object(QFileDialog,'getSaveFileName',return_value=(str(png),'PNG')):w.save_png()
            self.assertTrue(png.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))

    @unittest.skipUnless(importlib.util.find_spec('matplotlib') is not None,'No compatible Qt+Matplotlib runtime installed; real positive SaveFFT not performed')
    def test_real_available_dependency_fft_gui_png(self):
        w=self.w;w.set_mode('Palindromic Primes');w.view_mode.setCurrentText('FFT 2D');w.timer.stop();w.render()
        self.assertTrue(w._has_current_result())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'fft.png'
            with patch.object(QFileDialog,'getSaveFileName',return_value=(str(p),'PNG')):w.save_fft()
            self.assertTrue(p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
        w.view_mode.setCurrentText('Classic');w.timer.stop();w.render();self.assertTrue(w._has_current_result())

    def test_precise_missing_dependency_controlled_for_matrix_view(self):
        original=q.importlib.import_module
        def load(name,*a,**k):
            if name.startswith('matplotlib'):raise ModuleNotFoundError('missing',name='matplotlib')
            return original(name,*a,**k)
        with patch.object(q.importlib,'import_module',side_effect=load),patch.object(QMessageBox,'information') as message:
            self.w.show_matrix_tab(np.ones((3,5)),'FFT')
        message.assert_called_once();self.assertIsNone(self.w.analysis_tab)

    def test_transitive_missing_module_message_is_specific_and_not_mislabelled(self):
        w=self.w;w.render();original=w.current_data
        missing=ModuleNotFoundError("missing transitive module",name='plot_transitive_module')
        with patch.object(q,'_matplotlib_component',side_effect=missing), \
             patch.object(QMessageBox,'information') as message, \
             patch.object(QFileDialog,'getSaveFileName') as chooser:
            w.save_fft()
        chooser.assert_not_called();message.assert_called_once()
        self.assertIn('plot_transitive_module',message.call_args.args[2])
        self.assertNotIn('Matplotlib, which is unavailable',message.call_args.args[2])
        self.assertIs(w.current_data,original)

    def test_actual_resource_refusal_detaches_previous_population(self):
        w=self.w;w.set_mode('Palindromic Numbers');w.set_dims(51,25,2);w.start_spin.setValue(999999)
        w.timer.stop();w.render();old=w.current_data;old_source=w._render_provenance
        set_config(replace(get_config(),memory_budget_mb=1))
        w.set_mode('Palindromic Primes');w.timer.stop()
        with patch.object(QMessageBox,'warning') as warning:w.render()
        warning.assert_called_once();self.assert_neutral()
        self.assertEqual(old_source['configuration']['grid']['mode'],'Palindromic Numbers')
        self.assertGreater(old['numbers'].size,0)
        reset_config();w.start_spin.setValue(1);w.set_dims(5,3,3);w.timer.stop();w.render()
        self.assertTrue(w._has_current_result())

    def test_shared_legacy_refusal_is_also_neutral(self):
        w=self.w;w.render();old=w.current_data
        with patch.object(q,'projection',side_effect=MemoryError('controlled allocation')):w.render()
        self.assert_neutral();self.assertIsNotNone(old)
        w.render();self.assertTrue(w._has_current_result())

    def test_pending_mode_change_invalidates_tooltip_and_exports(self):
        w=self.w;w.geometry.setCurrentText('Triangular');w.set_mode('Palindromic Numbers');w.timer.stop();w.render()
        self.assertTrue(callable(w.image_view.cell_details))
        w.set_mode('Palindromic Primes');w.timer.stop();self.assert_neutral()
        w.render();self.assertTrue(w._has_current_result())
        self.assertEqual(w._render_provenance['configuration']['grid']['mode'],'Palindromic Primes')

    def test_late_result_is_discarded_without_relabelling_source(self):
        w=self.w;w.set_mode('Palindromic Numbers');w.timer.stop()
        original=q.projection
        def changes_configuration(*args,**kwargs):
            result=original(*args,**kwargs);w.start_spin.setValue(95);return result
        with patch.object(q,'projection',side_effect=changes_configuration):w.render()
        w.timer.stop();self.assert_neutral()
        w.render();self.assertTrue(w._has_current_result())
        self.assertEqual(w._render_provenance['configuration']['grid']['start'],95)

    def test_fast_mode_changes_publish_only_active_identity(self):
        w=self.w
        for mode in ('Primes',*PALINDROMIC_MODES,'Multiples of k')*3:w.set_mode(mode)
        w.timer.stop();w.render()
        self.assertTrue(w._has_current_result())
        self.assertEqual(w._render_provenance['configuration']['grid']['mode'],'Multiples of k')

    def test_cancelled_arithmetic_is_not_a_zero_population(self):
        w=self.w;w.render()
        with patch.object(q,'projection',side_effect=InterruptedError('requested')):w.render()
        self.assertEqual(w._result_state,'cancelled');self.assert_neutral()
        w.render();self.assertTrue(w._has_current_result())

    def test_invalid_gpu_and_even_triangular_x_recover(self):
        w=self.w;w.set_mode('Palindromic Primes');w.geometry.setCurrentText('Triangular');w.timer.stop();w.render()
        w.x_spin.setValue(6);w.timer.stop();self.assert_neutral()
        w.x_spin.setValue(5);w.backend.setCurrentText('GPU');w.timer.stop();self.assert_neutral()
        w.backend.setCurrentText('Auto');w.timer.stop();w.render();self.assertTrue(w._has_current_result())
