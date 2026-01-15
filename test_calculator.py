#!/usr/bin/env python3
"""
Test suite for the basic calculator
"""

import unittest
from calculator import add, subtract, multiply, divide, calculate

class TestCalculator(unittest.TestCase):
    """Test cases for calculator functions"""
    
    def test_add(self):
        """Test addition function"""
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(-5, 3), -2)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(1.5, 2.5), 4.0)
    
    def test_subtract(self):
        """Test subtraction function"""
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)
        self.assertEqual(subtract(0, 0), 0)
        self.assertEqual(subtract(5.5, 2.5), 3.0)
    
    def test_multiply(self):
        """Test multiplication function"""
        self.assertEqual(multiply(5, 3), 15)
        self.assertEqual(multiply(-5, 3), -15)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(2.5, 4), 10.0)
    
    def test_divide(self):
        """Test division function"""
        self.assertEqual(divide(6, 3), 2)
        self.assertEqual(divide(5, 2), 2.5)
        self.assertEqual(divide(-10, 2), -5)
        self.assertEqual(divide(0, 5), 0)
    
    def test_divide_by_zero(self):
        """Test division by zero raises error"""
        with self.assertRaises(ValueError):
            divide(5, 0)
    
    def test_calculate(self):
        """Test calculate function with different operators"""
        self.assertEqual(calculate(5, '+', 3), 8)
        self.assertEqual(calculate(5, '-', 3), 2)
        self.assertEqual(calculate(5, '*', 3), 15)
        self.assertEqual(calculate(6, '/', 3), 2)
    
    def test_invalid_operator(self):
        """Test invalid operator raises error"""
        with self.assertRaises(ValueError):
            calculate(5, '%', 3)
        with self.assertRaises(ValueError):
            calculate(5, '^', 3)

if __name__ == '__main__':
    unittest.main()
