import os,sys,unittest
from unittest.mock import patch
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
from PySide6.QtWidgets import QApplication
from qt_app import MainWindow

class GuiValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.app=QApplication.instance() or QApplication([])
    def setUp(self):
        self.w=MainWindow();self.w.x_spin.setValue(5);self.w.geometry.setCurrentText('Triangular');self.w.timer.stop()
    def tearDown(self): self.w.close();self.app.processEvents()
    def test_invalid_signals_and_recovery(self):
        errors=[]
        with patch.object(sys,'excepthook',lambda *args: errors.append(args)):
            self.w.x_spin.setValue(6)
            self.w.y_spin.setValue(11);self.w.z_spin.setValue(3)
            self.w.start_spin.setValue(17);self.w.plane.setCurrentText('XZ')
            self.w.render();self.app.processEvents()
        self.assertFalse(errors)
        self.assertIsNone(self.w.current_data)
        self.assertFalse(self.w.draw_button.isEnabled())
        self.w.x_spin.setValue(7);self.w.timer.stop();self.w.render()
        self.assertTrue(self.w.draw_button.isEnabled());self.assertIsNotNone(self.w.current_data)
    def test_lock_and_presets_do_not_change_triangular_dimensions(self):
        self.w.lock_ratio.setChecked(True)
        self.w.y_spin.setValue(11)
        self.assertEqual(self.w.x_spin.value(),5)
        before=(self.w.x_spin.value(),self.w.y_spin.value(),self.w.z_spin.value())
        self.w.apply_preset(30,30,12,'Primes',True,'Classic')
        self.assertEqual(before,(self.w.x_spin.value(),self.w.y_spin.value(),self.w.z_spin.value()))
    def test_sidebar_resolutions(self):
        self.w.show()
        for width,height in ((1024,768),(1280,720),(1366,768),(1500,900),(1920,1080)):
            self.w.resize(width,height);self.app.processEvents()
            scroll=self.w.sidebar_scroll
            self.assertEqual(scroll.horizontalScrollBar().maximum(),0)
            for widget in (self.w.x_spin,self.w.y_spin,self.w.z_spin,self.w.draw_button):
                point=widget.mapTo(scroll.widget(),widget.rect().topLeft())
                self.assertGreaterEqual(point.x(),0)
                self.assertLessEqual(point.x()+widget.width(),scroll.viewport().width())
