import unittest

import circle
import rectangle
import square
import triangle

class TestGeometricShapes(unittest.TestCase):

    def test_square_area(self):
        self.assertEqual(square.area(5), 25)

    def test_square_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_rectangle_area(self):
        self.assertEqual(rectangle.area(10, 4), 40)

    def test_rectangle_perimeter(self):
        self.assertEqual(rectangle.perimeter(10, 4), 28)

    def test_circle_area(self):
        self.assertAlmostEqual(circle.area(3), 28.27433, places=5)

    def test_circle_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.84956, places=5)

    def test_triangle_area(self):
        self.assertEqual(triangle.area(4, 5), 10.0)

    def test_triangle_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


class NegativeAndInvalidTests(unittest.TestCase):

    def test_circle_negative_area(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_circle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_rectangle_negative_area(self):
        with self.assertRaises(ValueError):
            rectangle.area(-4, 6)

    def test_rectangle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(4, -6)

    def test_square_negative_area(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_square_negative_perimeter(self):
        with self.assertRaises(ValueError):
            square.perimeter(-5)

    def test_triangle_negative_area(self):
        with self.assertRaises(ValueError):
            triangle.area(-4, 5)

    def test_triangle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(3, -4, 5) 


if __name__ == '__main__':
    unittest.main()
