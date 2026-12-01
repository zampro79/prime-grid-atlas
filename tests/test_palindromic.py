"""Independent decimal/prime expectations for the two PAL Boolean populations."""
import math
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import number_theory as nt
import compute_backend as cb
from atlas_engine import (GridConfig, PLACEMENTS, build_volume, clear_volume_cache,
                          grid_config_dict, grid_config_from_dict, overlay_metrics)
from triangular_geometry import TriangularGeometry
from triangular_mapping import TriangularLinearMapping, classify_triangular
from triangular_layers import TriangularLayers
from triangular_export import (make_configuration, prepare_result, export_bundle,
                               verify_bundle, save_configuration, load_configuration,
                               ExportBundle)
from app_config import get_config, set_config
from memory_policy import MemoryBudgetExceeded


def oracle_pal(n):
    return n >= 0 and str(n) == str(n)[::-1]


def oracle_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


class PalindromicTests(unittest.TestCase):
    def setUp(self):
        self.profile = get_config()
        self.requested = cb._requested_mode
        cb.configure_backend('CPU')
        clear_volume_cache()

    def tearDown(self):
        set_config(self.profile)
        cb.configure_backend(self.requested)
        clear_volume_cache()

    def test_reference_counts_and_exact_intersection(self):
        for end, count, ppcount in [(9,9,4),(99,18,5),(999,108,20),
                                   (9999,198,20),(99999,1098,113),(999999,1998,113)]:
            pal = list(nt.iter_palindromes(1,end))
            self.assertEqual(len(pal),count)
            self.assertEqual(pal, sorted(set(pal)))
            self.assertTrue(all(oracle_pal(n) for n in pal))
            independent = [n for n in pal if oracle_prime(n)]
            self.assertEqual(len(independent),ppcount)
            values=np.arange(1,end+1,dtype=np.int64)
            selected=nt.palindromic_mask(values,primes=True)
            self.assertEqual(values[selected].tolist(),independent)

    def test_prefix_boundaries_and_negative_zero(self):
        for lo,hi in [(-121,121),(0,9),(12,99),(95,105),(995,1005),
                      (9995,10005),(99995,100005),(12340,12440)]:
            expected=[n for n in range(lo,hi+1) if oracle_pal(n)]
            self.assertEqual(list(nt.iter_palindromes(lo,hi)),expected)
            values=np.arange(lo,hi+1,dtype=np.int64)
            np.testing.assert_array_equal(nt.palindromic_mask(values),[oracle_pal(n) for n in values])
            np.testing.assert_array_equal(nt.palindromic_mask(values,primes=True),
                                         [oracle_pal(n) and oracle_prime(int(n)) for n in values])
        self.assertEqual(list(nt.iter_palindromes(1,99,prime_candidates=True)),[2,3,4,5,6,7,8,9,11])

    def test_int64_endpoints_and_reversal_overflow(self):
        maximum=(1<<63)-1;minimum=-(1<<63)
        for n in [minimum,minimum+1,maximum-1,maximum,8085774586302733229,
                  1000000000000000001,2**53-1,2**53,2**53+1]:
            self.assertEqual(nt.is_palindromic_number(n),oracle_pal(n))
            self.assertEqual(list(nt.iter_palindromes(n,n)),[n] if oracle_pal(n) else [])
            self.assertEqual(bool(nt.palindromic_mask(np.array([n],dtype=np.int64))[0]),oracle_pal(n))
        for value in [True,np.bool_(False),1.0,maximum+1,minimum-1]:
            with self.assertRaises((TypeError,OverflowError)):nt.is_palindromic_number(value)
        with self.assertRaises(TypeError):nt.palindromic_mask(np.array([1.0]))
        with self.assertRaises(OverflowError):nt.palindromic_mask(np.array([2**63],dtype=np.uint64))
        with self.assertRaises(ValueError):list(nt.iter_palindromes(10,9))

    def test_high_start_resource_refusal_is_not_empty_classification(self):
        for lo,hi in [(1000000000000,1000000099999),(9999999999999500,10000000000000500)]:
            values=np.arange(hi-lo+1,dtype=np.int64)+lo
            expected=[n for n in range(lo,hi+1) if oracle_pal(n)]
            self.assertEqual(values[nt.palindromic_mask(values)].tolist(),expected)
            with patch.object(nt,'prime_mask_for_values',side_effect=AssertionError('must refuse before sieve')):
                with self.assertRaises(MemoryBudgetExceeded):nt.palindromic_mask(values,primes=True)
        # Mathematically empty candidate sets do not require a primality sieve.
        self.assertFalse(nt.palindromic_mask(np.array([10**17,10**17+1]),primes=True).any())

    def test_preallocation_and_cancellation(self):
        with patch.object(nt,'require_memory',side_effect=MemoryBudgetExceeded(
                nt.MemoryEstimate('test',temporary=100),__import__('memory_policy').BudgetInfo(1,'test','test'))):
            with patch.object(nt.np,'zeros',side_effect=AssertionError('allocation before admission')):
                with self.assertRaises(MemoryBudgetExceeded):nt.palindromic_mask(np.arange(100))
        for primes in (False,True):
            calls=[]
            def cancel():
                calls.append(1)
                return len(calls)>=3
            with self.assertRaises(InterruptedError):nt.palindromic_mask(np.arange(10000),primes=primes,cancel=cancel)
        self.assertEqual(nt.palindromic_mask(np.array([],dtype=np.int64)).size,0)

    def test_all_rectangular_placements_keep_numeric_positions(self):
        for mode in nt.PALINDROMIC_MODES:
            for placement in PLACEMENTS:
                n,mask=build_volume(GridConfig(5,4,3,mode,19,placement,95))
                expected=np.array([oracle_pal(int(v)) and (mode==nt.PALINDROMIC_MODES[0]
                    or oracle_prime(int(v))) for v in n.flat]).reshape(n.shape)
                np.testing.assert_array_equal(mask,expected)
                self.assertEqual(sorted(n.flat),list(range(95,155)))
                n.flat[0]=-999;mask[:]=False
                n2,m2=build_volume(GridConfig(5,4,3,mode,19,placement,95))
                self.assertNotEqual(int(n2.flat[0]),-999)
                np.testing.assert_array_equal(m2,expected)
                clear_volume_cache()

    def test_triangular_strategies_sections_and_degenerate_domains(self):
        for shape in [(1,1,1),(1,4,3),(5,1,3),(7,5,4)]:
            g=TriangularGeometry(*shape,start=95);layers=TriangularLayers(TriangularLinearMapping(g))
            n=TriangularLinearMapping(g).materialize()
            for mode in nt.PALINDROMIC_MODES:
                expected=np.array([oracle_pal(int(v)) and (mode==nt.PALINDROMIC_MODES[0]
                    or oracle_prime(int(v))) for v in n.flat]).reshape(n.shape)
                classified=classify_triangular(TriangularLinearMapping(g),mode,17)
                self.assertIsNone(classified.scalar_values)
                np.testing.assert_array_equal(classified.selected,expected)
                for strategy in ('integral','blocked','streaming'):
                    a=layers.accumulate_xy(mode,17,strategy=strategy,block_layers=2)
                    np.testing.assert_array_equal(a.hits,expected.sum(axis=0))
                    np.testing.assert_allclose(a.frequencies,expected.sum(axis=0)/g.z)
                    self.assertEqual(a.total_selected,int(expected.sum()))
                for row in range(g.y):
                    section=layers.xz_section(row,mode,17)
                    valid=section.numbers[section.valid_mask]
                    expected_s=[oracle_pal(int(v)) and (mode==nt.PALINDROMIC_MODES[0] or oracle_prime(int(v))) for v in valid]
                    np.testing.assert_array_equal(section.selected[section.valid_mask],expected_s)

    def test_backend_policy_including_warm_cache(self):
        cfg=GridConfig(3,3,1,'Palindromic Numbers')
        build_volume(cfg)
        with patch.object(cb,'_load_cupy',return_value=None):cb.configure_backend('GPU')
        with self.assertRaisesRegex(ValueError,'CPU only'):build_volume(cfg)
        with self.assertRaisesRegex(ValueError,'CPU only'):
            classify_triangular(TriangularLinearMapping(TriangularGeometry(1,1)),'Palindromic Primes')
        with patch.object(cb,'_load_cupy',return_value=None):cb.configure_backend('Auto')
        self.assertEqual(cb.require_arithmetic_backend('Palindromic Numbers'),'CPU')
        build_volume(cfg)

    def test_roundtrip_export_generic_metrics_and_incomplete_manifest(self):
        for mode in nt.PALINDROMIC_MODES:
            cfg=GridConfig(5,3,3,mode,37,geometry='Triangular')
            self.assertEqual(grid_config_from_dict(grid_config_dict(cfg)),cfg)
            config=make_configuration(cfg,'XY',2,True)
            with tempfile.TemporaryDirectory() as d:
                path=Path(d)/'config.json';save_configuration(path,config)
                self.assertEqual(load_configuration(path),config)
                result=prepare_result(config)
                dest=Path(d)/'complete';export_bundle(dest,result,application_version='1.1.0')
                verify_bundle(dest)
                self.assertEqual(result.config['arithmetic']['parameter'],37)
                writer=ExportBundle(Path(d)/'cancelled',result,application_version='1.1.0')
                writer.cancel();list(writer.steps())
                with self.assertRaises(ValueError):verify_bundle(Path(d)/'cancelled')
            with self.assertRaisesRegex(ValueError,'Prime-specific'):overlay_metrics(cfg)


class PalindromicGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PySide6.QtWidgets import QApplication
        cls.app=QApplication.instance() or QApplication([])

    def test_native_configuration_restore_from_incompatible_widget_state(self):
        from qt_app import MainWindow
        from PySide6.QtWidgets import QMessageBox
        w=MainWindow();w.timer.stop()
        try:
            w.x_spin.setValue(6);w.placement.setCurrentText('Boustrophedon')
            w.backend.setCurrentText('GPU');w.timer.stop()
            config=make_configuration(GridConfig(5,3,2,'Palindromic Primes',37,
                geometry='Triangular'),'XY',1,True)
            with patch.object(QMessageBox,'information',side_effect=AssertionError('unexpected conversion dialog')):
                w.apply_triangular_configuration(config)
            self.assertEqual(w.triangular_configuration(),config)
            self.assertEqual(w.geometry.currentText(),'Triangular')
            self.assertEqual(w.param.value(),37)
        finally:w.timer.stop();w.close();self.app.processEvents()

    def test_mode_backend_param_and_lifecycle(self):
        from qt_app import MainWindow
        for iteration in range(3):
            w=MainWindow();w.timer.stop()
            try:
                w.x_spin.setValue(5);w.y_spin.setValue(3);w.z_spin.setValue(2)
                w.param.setValue(37)
                for mode in nt.PALINDROMIC_MODES:
                    w.set_mode(mode);w.backend.setCurrentText('Auto');w.timer.stop()
                    self.assertFalse(w.param.isEnabled());self.assertEqual(w.param.value(),37)
                    self.assertTrue(all(not b.isEnabled() for b in w.configuration_actions
                        if b.text() in ('Module scan','Compare placements')))
                    w.render();self.assertIsNotNone(w.current_data)
                    self.assertEqual(w._render_provenance['compute']['effective_backend'],'CPU')
                    self.assertIn('CPU',w.backend_label.text())
                    w.backend.setCurrentText('GPU');w.timer.stop()
                    self.assertFalse(w.validate_current_configuration())
                    self.assertIsNone(w.current_data);self.assertFalse(w.draw_button.isEnabled())
                    w.backend.setCurrentText('CPU');w.timer.stop();w.render()
                    self.assertIsNotNone(w.current_data)
                w.geometry.setCurrentText('Triangular');w.timer.stop();w.render()
                self.assertIsNotNone(w.current_data)
                w.set_mode('Multiples of k');w.timer.stop()
                self.assertTrue(w.param.isEnabled());self.assertEqual(w.param.value(),37)
            finally:w.close();self.app.processEvents()
