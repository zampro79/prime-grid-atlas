import os,unittest
from unittest.mock import Mock
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
from PySide6.QtWidgets import QApplication
from qt_app import MainWindow

class ScanLifecycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])
    def test_join_precedes_python_worker_release(self):
        w=MainWindow();w.timer.stop();w.open_scan();tab=w.scan_tab
        worker=Mock();thread=Mock();tab.worker=worker;tab.thread=thread
        events=[]
        def wait():
            self.assertIs(tab.worker,worker)
            self.assertIs(tab.thread,thread)
            events.append('wait')
        thread.wait.side_effect=wait
        thread.deleteLater.side_effect=lambda:events.append('deleteLater')
        tab.thread_finished()
        thread.wait.assert_called_once_with()
        self.assertEqual(events,['wait','deleteLater'])
        self.assertIsNone(tab.worker);self.assertIsNone(tab.thread)
        w.timer.stop();w.close();self.app.processEvents()
