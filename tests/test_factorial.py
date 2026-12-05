import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "01_Actual_Lab_Problems" / "18.py"


class FactorialTests(unittest.TestCase):
    def test_factorial_for_sample_and_base_cases(self):
        for number, expected in [(0, 1), (1, 1), (6, 720)]:
            with self.subTest(number=number):
                self.assert_factorial_output(number, f"Factorial of {number} is {expected}")

    def test_negative_input(self):
        self.assert_factorial_output(-2, "Factorial is not defined for negative numbers.")

    def assert_factorial_output(self, number, expected):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=f"{number}\n",
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
        prompt = "Enter a non-negative number: "
        self.assertEqual(result.stdout, f"{prompt}{expected}\n")
