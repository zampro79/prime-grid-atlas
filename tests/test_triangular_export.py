"""Native triangular contracts; numerical expectations include direct small cases."""
import copy
import csv
import json
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import numpy as np
from atlas_engine import GridConfig, grid_config_from_dict
import triangular_export as e
from triangular_export_schema import schema, validate, read_json
from triangular_mapping import SUPPORTED_ARITHMETIC_MODES
from memory_policy import MemoryBudgetExceeded


def configuration(kind='xy_layer', mode='Primes'):
    return e.make_configuration(GridConfig(x=5,y=4,z=3,start=1,geometry='Triangular',mode=mode,param=6),
                                'XZ' if kind=='xz_section' else 'XY',
                                2 if kind!='xy_layer' else 1,kind=='xy_accumulation')


class TriangularExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
    def tearDown(self):self.tmp.cleanup()
    def bundle(self, kind='xy_layer',mode='Primes'):
        c=configuration(kind,mode);p=self.root/'bundle'
        e.export_bundle(p,e.prepare_result(c),application_version='1.1.0')
        return p,c
    def rehash(self,p,name):
        m=read_json(p/e.MANIFEST_NAME)
        for a in m['artifacts']:
            if a['path']==name:a.update(size=(p/name).stat().st_size,sha256=e.sha256_file(p/name))
        (p/e.MANIFEST_NAME).write_bytes(e.canonical_bytes(m))
    def test_all_thirteen_modes_and_scopes(self):
        for mode in SUPPORTED_ARITHMETIC_MODES:
            for kind in ('xy_layer','xy_accumulation','xz_section'):
                with self.subTest(mode=mode,kind=kind):
                    c=configuration(kind,mode);p=self.root/str(len(list(self.root.iterdir())))
                    m=e.export_bundle(p,e.prepare_result(c),application_version='1.1.0')
                    self.assertEqual(m['status'],'completed')
                    self.assertEqual(e.load_configuration(p/'configuration.json'),c)
                    raw=(p/'data.csv').read_bytes();self.assertNotIn(b'\r',raw);self.assertFalse(raw.startswith(b'\xef\xbb\xbf'))
    def test_order_valid_cells_and_independent_prime_layer(self):
        p,c=self.bundle();rows=list(csv.DictReader(io.StringIO((p/'data.csv').read_text()),delimiter=';'))
        # Core widths for X=5,Y=4 are independently half-up [1,3,3,5].
        self.assertEqual([sum(int(v['row'])==r for v in rows) for r in range(4)],[1,3,3,5])
        self.assertEqual([int(v['compact_index']) for v in rows],list(range(12)))
        self.assertEqual([int(v['integer']) for v in rows],list(range(13,25)))
        self.assertEqual([int(v['integer']) for v in rows if v['selected']=='1'],[13,17,19,23])
        self.assertEqual(read_json(p/'metrics.json')['metrics']['total_selected']['value'],4)
    def test_accumulation_progression_frequency_and_strategy_equivalence(self):
        tables=[]
        for strategy in ('integral','blocked','streaming'):
            c=configuration('xy_accumulation');c['processing'].update(strategy=strategy,block_layers=2)
            r=e.prepare_result(c);p=self.root/strategy
            # The writer cannot invoke the computation factory or materialize T.
            with patch.object(e,'prepare_result',side_effect=AssertionError('hidden computation')), \
                    patch.object(e.TriangularLinearMapping,'materialize',side_effect=AssertionError('T allocation')):
                m=e.export_bundle(p,r,application_version='1.1.0')
            self.assertEqual(m['execution']['strategy'],strategy);tables.append((p/'data.csv').read_bytes())
        self.assertEqual(tables[0],tables[1]);self.assertEqual(tables[1],tables[2])
        self.assertNotIn(b';integer;',tables[0]);self.assertIn(b';base_integer;step;hits;frequency\n',tables[0])
    def test_roundtrip_int64_without_float_conversion(self):
        c=configuration(mode='Multiples of k');c['geometry'].update(x=1,y=1,z=1,start=2**53+1);c['selection']['layer']=0
        p=self.root/'c.json';e.save_configuration(p,c);self.assertEqual(e.load_configuration(p),c)
        self.assertEqual(next(e.iter_rows(e.prepare_result(c)))[7],2**53+1)
        with self.assertRaises(FileExistsError):e.save_configuration(p,c)
    def test_configuration_negative_matrix(self):
        for section,key,value in [('geometry','x',4),('geometry','x',0),('geometry','placement','Spiral'),
             ('geometry','z',False),('selection','layer',3),('processing','backend_requested','GPU'),
             ('processing','strategy','streaming'),('visual','view','FFT 2D')]:
            c=configuration();c[section][key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError):e.validate_configuration(c)
    def test_strict_json_duplicate_nonfinite_and_version(self):
        p=self.root/'bad.json'
        for raw in ('{"x":1,"x":2}','{"x":NaN}','{"x":Infinity}','{"x":1e999}'):
            p.write_text(raw)
            with self.assertRaises(ValueError):read_json(p)
        c=configuration();c['schema']='pga.triangular.configuration/2.0'
        with self.assertRaises(ValueError):e.validate_configuration(c)
    def test_metrics_state_does_not_allow_zero_filler(self):
        r=e.metrics_document(e.prepare_result(configuration()));r['metrics']['fft']['value']=0
        with self.assertRaises(ValueError):validate(r,schema('metrics'))
    def test_native_provenance_no_prototype_hash_complete_sources(self):
        p,_=self.bundle();m=e.verify_bundle(p)
        self.assertEqual(m['software'],dict(application_version='1.1.0',prototype=False))
        self.assertEqual({v['path'] for v in m['source']['files']},set(e.SOURCE_FILES))
        self.assertEqual(m['source']['loaded_code_identity'],'not_verified')
        for v in m['source']['files']:self.assertFalse(Path(v['path']).is_absolute())
    def test_no_git_identity_is_unknown_not_invented(self):
        observed=e.collect_source_identity(e.ROOT,e.SOURCE_FILES);observed['git'].update(commit=None,dirty=None)
        with patch.object(e,'collect_source_identity',return_value=observed):
            j=e.ExportBundle(self.root/'b',e.prepare_result(configuration()),application_version='1.1.0')
        self.assertIsNone(j.manifest['source']['commit']);self.assertIsNone(j.manifest['source']['dirty'])
    def test_checksum_size_missing_and_partial_rejected(self):
        p,_=self.bundle();original=read_json(p/e.MANIFEST_NAME)
        for key,value in [('sha256',None),('size',None),('sha256','0'*64),('size',0),('status','invalid'),('required',False)]:
            m=copy.deepcopy(original);m['artifacts'][0][key]=value;(p/e.MANIFEST_NAME).write_bytes(e.canonical_bytes(m))
            with self.subTest(key=key,value=value),self.assertRaises(ValueError):e.verify_bundle(p)
        (p/e.MANIFEST_NAME).write_bytes(e.canonical_bytes(original));(p/'metrics.json').unlink()
        with self.assertRaises(ValueError):e.verify_bundle(p)
    def test_hash_valid_but_structurally_invalid_content(self):
        p,_=self.bundle();(p/'metrics.json').write_text('{}');self.rehash(p,'metrics.json')
        with self.assertRaises(ValueError):e.verify_bundle(p)
    def test_hash_valid_but_scientifically_incoherent_metrics(self):
        p,_=self.bundle();m=read_json(p/'metrics.json');m['metrics']['total_selected']['value']+=1
        (p/'metrics.json').write_bytes(e.canonical_bytes(m));self.rehash(p,'metrics.json')
        with self.assertRaises(ValueError):e.verify_bundle(p)
    def test_tampered_coordinate_and_padding_rejected(self):
        p,c=self.bundle();raw=(p/'data.csv').read_text().replace('0;0;0;0;0;1;', '0;0;0;1;2;1;',1)
        (p/'data.csv').write_text(raw);self.rehash(p,'data.csv')
        with self.assertRaises(ValueError):e.verify_bundle(p)
    def test_cancel_before_any_artifact_and_running_empty(self):
        j=e.ExportBundle(self.root/'b',e.prepare_result(configuration()),application_version='1.1.0');steps=j.steps()
        next(steps);m=e.verify_bundle(j.destination,require_completed=False)
        self.assertEqual(m['status'],'running');self.assertEqual(m['artifacts'],[])
        j.cancel();list(steps);self.assertEqual(j.status,'cancelled')
        e.verify_bundle(j.destination,require_completed=False)
        with self.assertRaises(ValueError):e.verify_bundle(j.destination)
    def test_cancel_partial_actual_bytes(self):
        c=configuration('xy_accumulation');c['geometry'].update(x=301,y=100,z=3)
        j=e.ExportBundle(self.root/'b',e.prepare_result(c),application_version='1.1.0');steps=j.steps()
        while True:
            next(steps)
            if (j.destination/'data.csv.part').exists():break
        j.cancel();list(steps);m=e.verify_bundle(j.destination,require_completed=False)
        self.assertEqual(m['status'],'cancelled');self.assertTrue(any(a['status']=='partial' for a in m['artifacts']))
    def test_failure_records_missing_without_fake_hashes(self):
        j=e.ExportBundle(self.root/'b',e.prepare_result(configuration()),application_version='1.1.0')
        with patch.object(j,'_csv_chunks',side_effect=OSError('test full storage')):
            with self.assertRaises(OSError):list(j.steps())
        m=e.verify_bundle(j.destination,require_completed=False);self.assertEqual(m['status'],'failed')
        self.assertTrue(any(a['status']=='missing' and a['sha256'] is None for a in m['artifacts']))
    def test_preexisting_directory_and_symlink_untouched(self):
        p=self.root/'b';p.mkdir();(p/'original').write_text('keep')
        with self.assertRaises(FileExistsError):e.export_bundle(p,e.prepare_result(configuration()),application_version='1.1.0')
        self.assertEqual((p/'original').read_text(),'keep')
        link=self.root/'link';link.symlink_to(p,target_is_directory=True)
        with self.assertRaises(FileExistsError):e.export_bundle(link,e.prepare_result(configuration()),application_version='1.1.0')
    def test_preallocation_budget_and_no_large_geometry_metadata(self):
        c=configuration();c['geometry']['y']=10**12
        with patch.object(e,'TriangularGeometry',side_effect=AssertionError('allocated')):
            with self.assertRaises(ValueError):e.validate_configuration(c)
        c=configuration()
        with patch.object(e,'require_memory',side_effect=MemoryBudgetExceeded.__new__(MemoryBudgetExceeded)):
            with self.assertRaises(MemoryBudgetExceeded):e.prepare_result(c)
    def test_snapshot_mutation_rejected(self):
        r=e.prepare_result(configuration('xy_accumulation'));r.config['processing']['strategy']='integral'
        with self.assertRaises(ValueError):e.ExportBundle(self.root/'b',r,application_version='1.1.0')
    def test_rectangular_configuration_legacy_default_preserved(self):
        self.assertEqual(grid_config_from_dict(dict(x=3,y=4,z=2)).geometry,'Rectangular')
        with self.assertRaises(ValueError):e.make_configuration(GridConfig(),'XY',0,False)


class TriangularExportGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PySide6.QtWidgets import QApplication
        cls.app=QApplication.instance() or QApplication([])
    def setUp(self):
        from qt_app import MainWindow
        self.tmp=tempfile.TemporaryDirectory();self.w=MainWindow();self.w.x_spin.setValue(5)
        self.w.geometry.setCurrentText('Triangular');self.w.y_spin.setValue(4);self.w.z_spin.setValue(3)
        self.w.timer.stop();self.w.render()
    def tearDown(self):self.w.close();self.app.processEvents();self.tmp.cleanup()
    def test_gui_roundtrip_and_bundle_with_real_viewport(self):
        c=self.w.triangular_configuration();self.w.apply_triangular_configuration(c)
        p=Path(self.tmp.name)/'b';j=self.w.start_triangular_export(p)
        for _ in range(10000):
            self.app.processEvents()
            if self.w._triangular_job is None:break
        self.assertEqual(j.status,'completed');e.verify_bundle(p)
        self.assertTrue((p/'preview.png').exists())
    def test_gui_invalid_stale_and_unsupported_strategy(self):
        self.w.x_spin.setValue(6);self.assertFalse(self.w.triangular_export_button.isEnabled())
        with self.assertRaises(ValueError):self.w.triangular_configuration()
        self.w.x_spin.setValue(7);self.w.timer.stop();self.w.render();self.w.start_spin.setValue(19);self.w.timer.stop()
        with self.assertRaises(ValueError):self.w.triangular_configuration()
        c=configuration('xy_accumulation');c['processing']['strategy']='integral'
        with self.assertRaises(ValueError):self.w.apply_triangular_configuration(c)
    def test_gui_close_cancels_active_job(self):
        j=self.w.start_triangular_export(Path(self.tmp.name)/'b',include_visual=False)
        self.w.advance_triangular_export();self.w.close()
        self.assertEqual(j.status,'cancelled');e.verify_bundle(j.destination,require_completed=False)

    def test_gui_immediate_close_before_first_timer_tick(self):
        j=self.w.start_triangular_export(Path(self.tmp.name)/'immediate',include_visual=False)
        self.w.close()
        self.assertEqual(j.status,'cancelled')
        self.assertIsNone(self.w._triangular_job)
        e.verify_bundle(j.destination,require_completed=False)
    def test_gui_rectangular_actions_and_triangular_config_range(self):
        c=configuration();c['geometry']['start']=2**53+1
        with self.assertRaises(ValueError):self.w.apply_triangular_configuration(c)
        self.w.geometry.setCurrentText('Rectangular');self.w.timer.stop();self.w.render()
        self.assertFalse(self.w.triangular_export_button.isEnabled());self.assertTrue(self.w.draw_button.isEnabled())

    def test_unsupported_actions_are_disabled_only_for_triangular(self):
        names=('3D view','Module scan','FFT 2D','Save FFT','Compare placements')
        self.assertTrue(all(not b.isEnabled() for b in self.w.configuration_actions if b.text() in names))
        self.w.geometry.setCurrentText('Rectangular');self.w.timer.stop();self.w.render()
        self.assertTrue(all(b.isEnabled() for b in self.w.configuration_actions if b.text() in names))
