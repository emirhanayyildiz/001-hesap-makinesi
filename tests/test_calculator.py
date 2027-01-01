import unittest

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location(
    "calculator",
    Path(__file__).resolve().parents[1] / "001_hesap_makinesi.py",
)
calculator = module_from_spec(spec)
spec.loader.exec_module(calculator)


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic_and_precedence(self):
        self.assertEqual(calculator.calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculator.calculate("(10 - 4) / 2"), 3)
        self.assertEqual(calculator.calculate("-5 + 8"), 3)
        self.assertEqual(calculator.calculate("2 ** 3"), 8)

    def test_rejects_code_execution_and_unsupported_syntax(self):
        for expression in [
            "__import__('os').system('echo unsafe')",
            "open('secret.txt')",
            "2 < 3",
            "[1, 2, 3]",
        ]:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    calculator.calculate(expression)

    def test_rejects_invalid_and_unbounded_input(self):
        for expression in ["", "1 / 0", "2 ** 101", "9 ** 101", "1" * 121]:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    calculator.calculate(expression)


if __name__ == "__main__":
    unittest.main()
