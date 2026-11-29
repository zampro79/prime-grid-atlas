import math
import os
import unittest
from unittest import mock
import numpy as np

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from compact_metrics import global_hit_metrics, conditional_occupancy
from triangular_metrics import triangular_metrics, compute_triangular_metrics
from triangular_geometry import TriangularGeometry, INT64_MIN
from triangular_mapping import TriangularLinearMapping, SUPPORTED_ARITHMETIC_MODES
from atlas_engine import GridConfig, projection


class TriangularMetricTests(unittest.TestCase):
    def test_analytical_histograms_and_densities(self):
        for hits,z,entropy,total,active in [([0],1,0,0,0),([1],1,0,1,1),
                ([0,0,0,0],3,0,0,0),([2,2,2,2],2,0,8,4),
                ([0,1,2,3],3,2,6,3),([0,0,1,1],1,1,2,2)]:
            h=np.array(hits,dtype=np.int64);m=global_hit_metrics(h,z)
            self.assertAlmostEqual(m['global_entropy'],entropy)
            self.assertEqual(m['total_selected'],total)
            self.assertEqual(m['active_positions'],active)
            self.assertEqual(m['inactive_positions'],len(h)-active)
            self.assertEqual(m['global_density'],total/(len(h)*z))
            np.testing.assert_array_equal(m['frequencies'],h/z)
            self.assertEqual(sum(m['hit_histogram'].values()),len(h))
    def test_exact_large_counts_and_rejection(self):
        z=np.iinfo(np.int64).max
        self.assertEqual(global_hit_metrics(np.array([z,z],np.int64),z)['total_selected'],2*z)
        for h in [np.zeros((2,2),dtype=int),np.array([0.5]),np.array([-1]),np.array([3])]:
            with self.assertRaises((ValueError,TypeError)):global_hit_metrics(h,2)
        with self.assertRaises(ValueError):global_hit_metrics(np.array([],dtype=int),2)
    def test_empty_condition_groups_and_int64_min(self):
        h=np.array([0,1,2],dtype=int)
        for mask in [np.zeros(3,bool),np.ones(3,bool)]:
            m=conditional_occupancy(h,mask)
            self.assertEqual(m['coprime_count']+m['noncoprime_count'],3)
            self.assertEqual(m['coprime_alive_count']+m['noncoprime_alive_count'],2)
            self.assertEqual(m['coprime_alive_ratio'] if not mask.any() else m['noncoprime_alive_ratio'],0)
        m=triangular_metrics(TriangularGeometry(1,1,1,INT64_MIN),np.array([0],np.int64))
        self.assertEqual((m['coprime_count'],m['phi_ratio'],m['omega'],m['tau']),(1,1,0,1))
    def test_all_modes_cross_geometry_and_strategies(self):
        for x,y,z in [(1,7,3),(7,1,2),(5,3,3),(5,4,3),(5,5,3),(9,3,1)]:
            g=TriangularGeometry(x,y,z,-3);mapping=TriangularLinearMapping(g)
            for mode in SUPPORTED_ARITHMETIC_MODES:
                expected=projection(GridConfig(g.layer_capacity,1,z,mode,6,start=-3),'XY',z-1,True)['hits'].ravel()
                for strategy in ['streaming','blocked','integral']:
                    m=compute_triangular_metrics(mapping,mode,6,strategy=strategy,block_layers=2)
                    np.testing.assert_array_equal(m['hits'],expected)
                    self.assertEqual(m['total_selected'],int(expected.sum()))
                    self.assertEqual(sum(m['row_counts']),m['total_selected'])
                    for count,width,density in zip(m['row_counts'],g.widths,m['row_densities']):
                        self.assertEqual(density,count/(width*z))
    def test_no_canvas_and_input_output_isolation(self):
        g=TriangularGeometry(5,3,2);h=np.arange(9,dtype=np.int64)%3;original=h.copy()
        with mock.patch('triangular_layers.TriangularLayers.to_canvas',side_effect=AssertionError('canvas used')):
            m=compute_triangular_metrics(TriangularLinearMapping(g))
        self.assertEqual(m['valid_positions'],9)
        out=triangular_metrics(g,h);out['hits'][:]=0
        np.testing.assert_array_equal(h,original)
        with self.assertRaises(ValueError):triangular_metrics(g,np.zeros((3,5),dtype=int))
    def test_natural_diagnostics_and_prime_exception(self):
        from number_theory import euler_phi_ratio,omega_int
        for y in range(1,20):
            g=TriangularGeometry(2*y-1,y,2)
            m=compute_triangular_metrics(TriangularLinearMapping(g))
            self.assertEqual(m['step'],y*y)
            self.assertAlmostEqual(m['phi_ratio'],euler_phi_ratio(y))
            self.assertEqual(m['omega'],omega_int(y))
            for i,h in enumerate(m['hits']):
                d=math.gcd(1+i,g.layer_capacity)
                if d>1:
                    prime=all(d%q for q in range(2,math.isqrt(d)+1))
                    expected=sum(1+i+k*g.layer_capacity==d for k in range(2)) if prime else 0
                    self.assertEqual(h,expected)
    def test_memory_rejection_precedes_histogram(self):
        from memory_policy import MemoryBudgetExceeded,BudgetInfo,MemoryEstimate
        error=MemoryBudgetExceeded(MemoryEstimate('test',temporary=2),BudgetInfo(1,'test','test'))
        with mock.patch('compact_metrics.require_memory',side_effect=error),mock.patch('compact_metrics.np.unique') as unique:
            with self.assertRaises(MemoryBudgetExceeded):global_hit_metrics(np.ones(3,dtype=int),1)
            unique.assert_not_called()


class TriangularMetricGuiTests(unittest.TestCase):
    def test_metric_label_and_invalid_recovery(self):
        from PySide6.QtWidgets import QApplication
        from qt_app import MainWindow
        app=QApplication.instance() or QApplication([]);w=MainWindow()
        try:
            w.set_dims(5,3,3);w.geometry.setCurrentText('Triangular');w.overlay.setChecked(True);w.level.setValue(2);w.timer.stop();w.render()
            self.assertIn('Hit histogram entropy',w.scientific_metrics_label.text())
            self.assertIn('scientific_metrics',w.current_data)
            w.x_spin.setValue(6);self.assertEqual(w.scientific_metrics_label.text(),'')
            w.x_spin.setValue(5);w.timer.stop();w.render();self.assertIn('Step N=9',w.scientific_metrics_label.text())
            w.plane.setCurrentText('XZ');w.timer.stop();w.render();self.assertEqual(w.scientific_metrics_label.text(),'')
        finally:w.timer.stop();w.close();app.processEvents()
