import os,unittest
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
from PySide6.QtWidgets import QApplication,QGraphicsTextItem
from qt_app import MainWindow

class GuiPresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])
    def test_blank_invalid_canvas_and_automatic_recovery(self):
        w=MainWindow()
        try:
            w.x_spin.setValue(5);w.geometry.setCurrentText('Triangular');w.timer.stop();w.render()
            w.image_view.scale(15,15)
            w.x_spin.setValue(6)
            self.assertIn('odd',w.capacity_label.text())
            self.assertIsNone(w.current_data)
            self.assertFalse(w.draw_button.isEnabled())
            self.assertFalse(any(isinstance(i,QGraphicsTextItem) for i in w.image_view.scene().items()))
            self.assertTrue(w.image_view._item.pixmap().isNull())
            self.assertEqual(w.image_view._text_items,[])
            w.x_spin.setValue(7)
            self.assertNotIn('Invalid',w.capacity_label.text())
            w.timer.stop();w.render()
            self.assertTrue(w.draw_button.isEnabled());self.assertIsNotNone(w.current_data)
            self.assertFalse(any(isinstance(i,QGraphicsTextItem) for i in w.image_view.scene().items()))
        finally:w.timer.stop();w.close();self.app.processEvents()
    def test_initial_sidebar_without_manual_splitter_resize(self):
        for width,height in ((1024,768),(1280,720),(1366,768),(1500,900),(1920,1080)):
            w=MainWindow()
            try:
                w.resize(width,height);w.show();self.app.processEvents();w.timer.stop()
                self.assertEqual(w.sidebar_scroll.horizontalScrollBar().maximum(),0)
                sizes=w.grid_splitter.sizes()
                self.assertGreaterEqual(sizes[0],290)
                self.assertLessEqual(sizes[0],470)
                self.assertGreaterEqual(sizes[1],320)
            finally:w.close();self.app.processEvents()
