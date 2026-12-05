"""Deterministic LIF-01 regression checks; no scan thread is started."""
import os
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import QApplication
import qt_app


class SignalWorker(QObject):
    finished = Signal(list)

    def __init__(self):
        super().__init__()
        self.cancelled = False


class SignalThread(QObject):
    finished = Signal()

    def __init__(self, events):
        super().__init__()
        self.events = events

    def wait(self):
        self.events.append('wait')
        return True

    def deleteLater(self):
        self.events.append('deleteLater')


class ScanRestartLifecycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.window = qt_app.MainWindow()
        self.window.timer.stop()
        self.window.open_scan()
        self.window.timer.stop()
        self.tab = self.window.scan_tab
        self.worker = Mock()
        self.worker.cancelled = False
        self.thread = Mock()
        self.thread.wait.return_value = True
        self.tab.worker = self.worker
        self.tab.thread = self.thread
        self.generation = qt_app._ScanGeneration(self.worker, self.thread)
        self.tab._scan_generation = self.generation
        self.tab.scan_metadata = {'_scan': {'status': 'running'}}
        self.tab._experiment_status = 'running'
        self.tab.run_button.setEnabled(False)
        self.tab.cancel_button.setEnabled(True)

    def tearDown(self):
        self.tab.worker = None
        self.tab.thread = None
        self.tab._scan_generation = None
        self.tab._scan_relay = None
        self.tab._scan_cleanup_in_progress = False
        self.tab._scan_thread_finished_pending = False
        self.tab._scan_error_dialog_active = False
        self.window.timer.stop()
        self.window.close()
        self.app.processEvents()

    def finish(self, sender=None, rows=None):
        with patch.object(self.tab, 'sender', return_value=self.worker if sender is None else sender):
            self.tab.scan_finished(self.generation if sender is None or sender is self.worker else sender, [] if rows is None else rows)

    def cleanup(self, sender=None):
        with patch.object(self.tab, 'sender', return_value=self.thread if sender is None else sender):
            with patch.object(self.window, 'backend_changed'):
                self.tab.thread_finished(self.generation)

    def test_reg_01_result_keeps_run_disabled_until_cleanup(self):
        result = []
        self.finish(rows=result)
        self.assertIs(self.tab.rows, result)
        self.assertEqual(self.tab.scan_metadata['_scan']['status'], 'completed')
        self.assertFalse(self.tab.run_button.isEnabled())
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.tab.cancel_scan()  # A terminal result must remain completed.
        self.worker.cancel.assert_not_called()
        self.assertEqual(self.tab.scan_metadata['_scan']['status'], 'completed')
        self.cleanup()
        self.assertTrue(self.tab.run_button.isEnabled())
        self.assertIsNone(self.tab.worker)
        self.assertIsNone(self.tab.thread)

    def test_reg_02_guard_precedes_all_start_side_effects(self):
        before_metadata = self.tab.scan_metadata
        with patch.object(qt_app, 'ScanWorker') as new_worker, \
             patch.object(qt_app, 'QThread') as new_thread, \
             patch.object(qt_app, 'require_memory') as memory_check, \
             patch.object(qt_app, 'collect_source_identity') as source_check:
            self.tab.run_button.setEnabled(True)  # UI state cannot bypass the guard.
            self.tab.start_scan()
        new_worker.assert_not_called()
        new_thread.assert_not_called()
        memory_check.assert_not_called()
        source_check.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertIs(self.tab.scan_metadata, before_metadata)

    def test_reg_03_stale_or_missing_thread_sender_cannot_cleanup_current(self):
        stale = Mock()
        for sender in (stale, None):
            with self.subTest(sender=sender):
                with patch.object(self.tab, 'sender', return_value=sender):
                    self.tab.thread_finished(sender)
                self.thread.wait.assert_not_called()
                self.thread.deleteLater.assert_not_called()
                self.assertIs(self.tab.worker, self.worker)
                self.assertIs(self.tab.thread, self.thread)
                self.assertFalse(self.tab.run_button.isEnabled())

    def test_reg_04_stale_and_duplicate_worker_callbacks_are_ignored(self):
        stale = Mock()
        with patch.object(self.tab, 'sender', return_value=stale):
            self.tab.scan_finished(stale, [{'stale': True}])
            self.tab.scan_failed(stale, 'stale failure')
            self.tab.scan_progress(stale, 1, 2)
            self.tab.scan_backend_status(stale, 'stale backend')
        self.assertEqual(self.tab.rows, [])
        self.assertEqual(self.tab._experiment_status, 'running')
        self.finish(rows=[])
        original = self.tab.rows
        with patch.object(self.tab, 'sender', return_value=self.worker):
            self.tab.scan_finished(self.generation, [{'duplicate': True}])
            with patch.object(qt_app.QMessageBox, 'critical') as dialog:
                self.tab.scan_failed(self.generation, 'duplicate')
        dialog.assert_not_called()
        self.assertIs(self.tab.rows, original)
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_current_progress_and_backend_status_stop_after_terminal_result(self):
        with patch.object(self.tab, 'sender', return_value=self.worker):
            self.tab.scan_progress(self.generation, 1, 3)
            self.tab.scan_backend_status(self.generation, 'current backend')
        self.assertEqual(self.tab.progress.value(), 1)
        self.assertEqual(self.tab.progress.maximum(), 3)
        self.assertEqual(self.tab.scan_metadata['_scan']['backend_runtime_policy'], 'current backend')
        self.finish()
        with patch.object(self.tab, 'sender', return_value=self.worker):
            self.tab.scan_progress(self.generation, 2, 3)
            self.tab.scan_backend_status(self.generation, 'late backend')
        self.assertEqual(self.tab.progress.value(), 1)
        self.assertEqual(self.tab.scan_metadata['_scan']['backend_runtime_policy'], 'current backend')

    def test_reg_05_cleanup_order_and_new_start_after_release(self):
        events = []
        def wait():
            self.assertIs(self.tab.worker, self.worker)
            self.assertIs(self.tab.thread, self.thread)
            events.append('wait')
            return True
        self.thread.wait.side_effect = wait
        self.thread.deleteLater.side_effect = lambda: events.append('deleteLater')
        self.finish()
        self.cleanup()
        self.assertEqual(events, ['wait', 'deleteLater'])
        self.assertIsNone(self.tab.worker)
        self.assertIsNone(self.tab.thread)
        self.assertTrue(self.tab.run_button.isEnabled())
        new_worker, new_thread = Mock(), Mock()
        with patch.object(qt_app, 'ScanWorker', return_value=new_worker), \
             patch.object(qt_app, 'QThread', return_value=new_thread), \
             patch.object(qt_app, 'require_memory'), \
             patch.object(qt_app, 'collect_source_identity', return_value={}):
            self.tab.start_scan()
        self.assertIs(self.tab.worker, new_worker)
        self.assertIs(self.tab.thread, new_thread)
        new_thread.start.assert_called_once_with()

    def test_reg_06_modal_reentrancy_keeps_guard_until_dialog_returns(self):
        def modal(*_args):
            self.assertFalse(self.tab.run_button.isEnabled())
            self.cleanup()
            self.assertIsNone(self.tab.thread)
            self.assertFalse(self.tab.run_button.isEnabled())
            with patch.object(qt_app, 'ScanWorker') as new_worker:
                self.tab.start_scan()
            new_worker.assert_not_called()
        with patch.object(self.tab, 'sender', return_value=self.worker), \
             patch.object(qt_app.QMessageBox, 'critical', side_effect=modal):
            self.tab.scan_failed(self.generation, 'expected test error')
        self.assertEqual(self.tab._experiment_status, 'failed')
        self.assertTrue(self.tab.run_button.isEnabled())

    def test_reg_07_cancellation_is_cooperative_and_stale_cancel_is_blocked(self):
        self.tab.cancel_scan()
        self.worker.cancel.assert_called_once_with()
        self.finish()
        self.assertEqual(self.tab.scan_metadata['_scan']['status'], 'cancelled')
        self.tab.cancel_scan()
        self.worker.cancel.assert_called_once_with()
        self.assertIs(self.tab.thread, self.thread)
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_reg_08_close_defers_until_cleanup_and_preserves_timeout(self):
        self.thread.isRunning.return_value = True
        self.thread.wait.return_value = False
        self.assertFalse(self.tab._scan_can_close())
        self.worker.cancel.assert_called_once_with()
        self.thread.quit.assert_called_once_with()
        self.thread.wait.assert_called_once_with(5000)
        self.assertIs(self.tab.thread, self.thread)
        self.thread.reset_mock()
        self.thread.isRunning.return_value = True
        self.thread.wait.return_value = True
        self.assertFalse(self.tab._scan_can_close())
        self.assertIs(self.tab.thread, self.thread)
        self.finish()
        self.cleanup()
        self.assertTrue(self.tab._scan_can_close())

    def test_wait_failure_keeps_references_and_run_disabled(self):
        self.finish()
        self.thread.wait.return_value = False
        self.cleanup()
        self.thread.deleteLater.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertFalse(self.tab.run_button.isEnabled())
        self.assertTrue(self.tab._scan_cleanup_in_progress)

    def test_wait_exception_latches_cleanup_and_preserves_references(self):
        self.finish()
        self.thread.wait.side_effect = RuntimeError('synthetic wait failure')
        with self.assertRaisesRegex(RuntimeError, 'synthetic wait failure'):
            self.cleanup()
        self.thread.deleteLater.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertTrue(self.tab._scan_cleanup_in_progress)
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_missing_terminal_sender_does_not_allow_cleanup_or_restart(self):
        with patch.object(self.tab, 'sender', return_value=None):
            self.tab.scan_finished(None, [{'unattributed': True}])
        self.assertFalse(self.tab._scan_terminal_received)
        self.cleanup()
        self.thread.wait.assert_not_called()
        self.thread.deleteLater.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertFalse(self.tab.run_button.isEnabled())
        self.assertFalse(self.tab._scan_can_close())

    def test_thread_finished_before_result_waits_for_matching_terminal(self):
        self.cleanup()
        self.assertTrue(self.tab._scan_thread_finished_pending)
        self.thread.wait.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertFalse(self.tab.run_button.isEnabled())
        with patch.object(self.window, 'backend_changed'):
            self.finish()
        self.thread.wait.assert_called_once_with()
        self.thread.deleteLater.assert_called_once_with()
        self.assertFalse(self.tab._scan_thread_finished_pending)
        self.assertIsNone(self.tab.worker)
        self.assertIsNone(self.tab.thread)
        self.assertTrue(self.tab.run_button.isEnabled())

    def test_cleanup_ui_exception_keeps_application_guard_latched(self):
        self.finish()
        with patch.object(self.tab, 'sender', return_value=self.thread), \
             patch.object(self.window, 'backend_changed', side_effect=RuntimeError('synthetic UI failure')):
            with self.assertRaisesRegex(RuntimeError, 'synthetic UI failure'):
                self.tab.thread_finished(self.generation)
        self.assertIsNone(self.tab.worker)
        self.assertIsNone(self.tab.thread)
        self.assertTrue(self.tab._scan_cleanup_in_progress)
        with patch.object(qt_app, 'ScanWorker') as new_worker:
            self.tab.start_scan()
        new_worker.assert_not_called()
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_both_close_events_ignore_while_cleanup_is_pending(self):
        self.tab._scan_terminal_received = True
        child_event = QCloseEvent()
        self.tab.closeEvent(child_event)
        self.assertFalse(child_event.isAccepted())
        main_event = QCloseEvent()
        with patch.object(qt_app.QMessageBox, 'information'):
            self.window.closeEvent(main_event)
        self.assertFalse(main_event.isAccepted())
        self.thread.wait.assert_not_called()
        self.assertIs(self.tab.thread, self.thread)

    def test_real_qt_sender_identity_with_synthetic_objects(self):
        events = []
        worker = SignalWorker()
        thread = SignalThread(events)
        self.tab.worker = worker
        self.tab.thread = thread
        self.generation = qt_app._ScanGeneration(worker, thread)
        self.tab._scan_generation = self.generation
        relay = qt_app._ScanRelay(self.tab, self.generation)
        self.tab._scan_relay = relay
        worker.finished.connect(relay.finished)
        thread.finished.connect(relay.thread_finished)
        with patch.object(self.window, 'backend_changed'):
            worker.finished.emit([])
            self.assertFalse(self.tab.run_button.isEnabled())
            thread.finished.emit()
        self.assertEqual(events, ['wait', 'deleteLater'])
        self.assertIsNone(self.tab.worker)
        self.assertIsNone(self.tab.thread)
        self.assertTrue(self.tab.run_button.isEnabled())

    def test_p2_valid_terminal_without_sender_completes_cleanup(self):
        rows = [{'X': 7}]
        with patch.object(self.tab, 'sender', return_value=None):
            self.tab.scan_finished(self.generation, rows)
            self.assertIs(self.tab.rows, rows)
            self.assertFalse(self.tab.run_button.isEnabled())
            with patch.object(self.window, 'backend_changed'):
                self.tab.thread_finished(self.generation)
        self.thread.wait.assert_called_once_with()
        self.thread.deleteLater.assert_called_once_with()
        self.assertIsNone(self.tab._scan_generation)
        self.assertTrue(self.tab.run_button.isEnabled())

    def test_p2_old_generation_and_inconsistent_pair_are_fail_safe(self):
        old = qt_app._ScanGeneration(Mock(), Mock())
        with patch.object(qt_app.QMessageBox, 'critical') as dialog:
            self.tab.scan_finished(old, [{'X': 1}])
            self.tab.scan_failed(old, 'old')
            self.tab.thread_finished(old)
            original = self.generation.thread
            self.generation.thread = Mock()
            self.tab.scan_finished(self.generation, [{'X': 2}])
            self.tab.thread_finished(self.generation)
            self.generation.thread = original
        dialog.assert_not_called()
        self.thread.wait.assert_not_called()
        self.thread.deleteLater.assert_not_called()
        self.assertIs(self.tab.worker, self.worker)
        self.assertIs(self.tab.thread, self.thread)
        self.assertEqual(self.tab.rows, [])
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_p2_late_and_duplicate_s1_callbacks_cannot_touch_s2(self):
        s1 = self.generation
        self.finish()
        self.cleanup()
        worker2, thread2 = Mock(), Mock()
        worker2.cancelled = False
        thread2.wait.return_value = True
        with patch.object(qt_app, 'ScanWorker', return_value=worker2), \
             patch.object(qt_app, 'QThread', return_value=thread2), \
             patch.object(qt_app, 'require_memory'), \
             patch.object(qt_app, 'collect_source_identity', return_value={}):
            self.tab.start_scan()
        s2 = self.tab._scan_generation
        self.assertIsNot(s1, s2)
        self.tab.scan_finished(s1, [{'X': 1}])
        with patch.object(qt_app.QMessageBox, 'critical') as dialog:
            self.tab.scan_failed(s1, 'late error')
        self.tab.thread_finished(s1)
        self.tab.thread_finished(s1)
        dialog.assert_not_called()
        thread2.wait.assert_not_called()
        thread2.deleteLater.assert_not_called()
        self.assertIs(self.tab.worker, worker2)
        self.assertIs(self.tab.thread, thread2)
        self.assertIs(self.tab._scan_generation, s2)
        self.assertEqual(self.tab.rows, [])
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_geometry_cancel_preserves_partial_result_status(self):
        # Exercise the actual geometry signal and a cooperative ScanWorker:
        # request cancellation after its first of two metric calculations.
        self.window.x_spin.setValue(5)
        self.window.placement.setCurrentText('Linear')
        worker = qt_app.ScanWorker(5, 6, 5, 5, 1, 'XY', 1, 1, 'CPU')
        self.tab.worker = worker
        generation = qt_app._ScanGeneration(worker, self.thread)
        self.tab._scan_generation = generation
        self.thread.isRunning.return_value = True
        results, errors = [], []
        worker.finished.connect(results.append)
        worker.failed.connect(errors.append)
        original_metrics = qt_app.overlay_metrics

        def cancel_after_first(*args, **kwargs):
            metrics = original_metrics(*args, **kwargs)
            self.window.geometry.setCurrentText('Triangular')
            return metrics

        with patch.object(qt_app, 'overlay_metrics', side_effect=cancel_after_first):
            worker.run()
        self.assertEqual(errors, [])
        self.assertTrue(worker.cancelled)
        self.assertEqual(len(results), 1)
        self.assertEqual(len(results[0]), 1)  # Partial: one of two pairs.
        self.tab.scan_finished(generation, results[0])
        self.assertEqual(self.tab.scan_metadata['_scan']['status'], 'cancelled')
        self.assertEqual(self.tab._experiment_status, 'cancelled')
        self.assertTrue(generation.cancel_requested)
        self.assertIs(self.tab.rows, results[0])
        self.assertIs(self.tab.thread, self.thread)
        self.assertFalse(self.tab.run_button.isEnabled())
        with patch.object(self.window, 'backend_changed'):
            self.tab.thread_finished(generation)
        self.assertIs(self.tab.rows, results[0])
        self.assertIsNone(self.tab.worker)
        self.assertTrue(self.tab.run_button.isEnabled())
        self.window.geometry.setCurrentText('Rectangular')
        new_worker, new_thread = Mock(), Mock()
        with patch.object(qt_app, 'ScanWorker', return_value=new_worker), \
             patch.object(qt_app, 'QThread', return_value=new_thread), \
             patch.object(qt_app, 'require_memory'), \
             patch.object(qt_app, 'collect_source_identity', return_value={}):
            self.tab.start_scan()
        self.assertIs(self.tab.worker, new_worker)
        self.assertIs(self.tab.thread, new_thread)
        new_thread.start.assert_called_once_with()

    def test_stale_generation_cannot_request_cancellation_of_current_scan(self):
        stale = self.generation
        current_worker, current_thread = Mock(), Mock()
        current = qt_app._ScanGeneration(current_worker, current_thread)
        self.tab.worker = current_worker
        self.tab.thread = current_thread
        self.tab._scan_generation = current
        self.tab._cancel_scan_generation(stale)
        current_worker.cancel.assert_not_called()
        self.worker.cancel.assert_not_called()
        self.assertFalse(stale.cancel_requested)
        self.assertFalse(current.cancel_requested)
        self.assertIs(self.tab._scan_generation, current)
        self.assertIs(self.tab.thread, current_thread)
        self.assertFalse(self.tab.run_button.isEnabled())

    def test_late_cancel_preserves_historical_request_based_status(self):
        worker = qt_app.ScanWorker(5, 5, 5, 5, 1, 'XY', 1, 1, 'CPU')
        self.tab.worker = worker
        generation = qt_app._ScanGeneration(worker, self.thread)
        self.tab._scan_generation = generation
        results, errors = [], []
        worker.finished.connect(results.append)
        worker.failed.connect(errors.append)
        worker.run()  # Computation and emission have completed; delivery is pending.
        self.assertEqual(errors, [])
        self.assertEqual(len(results), 1)
        self.assertEqual(len(results[0]), 1)
        self.assertFalse(worker.cancelled)
        self.tab.cancel_scan()
        self.assertTrue(worker.cancelled)
        self.assertTrue(generation.cancel_requested)
        self.tab.scan_finished(generation, results[0])
        self.assertEqual(self.tab.scan_metadata['_scan']['status'], 'cancelled')
        self.assertIs(self.tab.rows, results[0])
        self.tab.cancel_scan()  # A request after terminal delivery is ignored.
        self.assertEqual(self.tab._experiment_status, 'cancelled')


if __name__ == '__main__':
    unittest.main()
