import unittest

from tools import calculator


class TestCalculator(unittest.TestCase):
    def test_divide_normal(self):
        result = calculator(25, 5, "divide")
        self.assertEqual(result, 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator(25, 0, "divide")

    def test_power(self):
        result = calculator(25, 2, "power")
        self.assertEqual(result, 625)


if __name__ == "__main__":
    unittest.main()