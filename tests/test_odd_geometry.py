import unittest
import numpy as np
from atlas_engine import GridConfig
from triangular_geometry import TriangularGeometry
from triangular_layers import TriangularLayers
from triangular_mapping import TriangularLinearMapping

class OddGeometryTests(unittest.TestCase):
    def test_binding_vectors_and_unit_canvas(self):
        for x,y,expected in ((5,3,[1,3,5]),(19,10,list(range(1,20,2))),
                             (9,5,[1,3,5,7,9]),(5,5,[1,3,3,5,5]),(9,3,[1,5,9])):
            g=TriangularGeometry(x,y)
            self.assertEqual(g.widths,tuple(expected))
            canvas=TriangularLayers(TriangularLinearMapping(g)).to_canvas(np.arange(g.layer_capacity))
            self.assertEqual(canvas.values.shape,(y,x))
            for row,w in enumerate(expected):
                columns=np.flatnonzero(canvas.valid_mask[row])
                np.testing.assert_array_equal(columns,np.arange((x-w)//2,(x+w)//2))
                self.assertTrue(canvas.valid_mask[row,x//2])
                self.assertEqual(g.horizontal_u2(row,w//2),0)
    def test_even_rejected_at_core_and_application(self):
        for x in range(2,130,2):
            with self.assertRaises(ValueError): TriangularGeometry(x,5)
            with self.assertRaises(ValueError): GridConfig(x,5,geometry='Triangular')
            self.assertEqual(GridConfig(x,5).x,x)
