import unittest
from calculator.calculator import calculate


class TestCalculator(unittest.TestCase):
    def test_operations(self) -> None:
        self.assertEqual(calculate(2, "+", 3), 5)  # type: ignore[arg-type]
        self.assertEqual(calculate(10, "-", 4), 6)  # type: ignore[arg-type]
        self.assertEqual(calculate(3, "*", 5), 15)  # type: ignore[arg-type]
        self.assertEqual(calculate(8, "/", 2), 4)  # type: ignore[arg-type]

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            calculate(5, "/", 0)  # type: ignore[arg-type]

    def test_invalid_operator(self) -> None:
        with self.assertRaises(ValueError):
            calculate(5, "%", 2)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()