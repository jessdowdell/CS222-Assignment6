import unittest
from Assignment6 import Calculator

class TestCalculator(unittest.TestCase):
    # Creates a calculator object before each test
    def setUp(self):
        self.calc = Calculator()

    # Test addition
    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    # Test subtraction
    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 4), 6)
    
    # Test multiplication
    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)

    # Test division
    def test_divide(self):
        self.assertEqual(self.calc.divide(12, 3), 4)

    # Test divide by zero
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)
if __name__ == "__main__":
    unittest.main()