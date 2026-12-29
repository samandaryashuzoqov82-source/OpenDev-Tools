
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from code_checker import validate_python_code


class TestCodeChecker(unittest.TestCase):

    def test_valid_python_code(self):
        code = "print('Hello World')"
        self.assertTrue(validate_python_code(code))

    def test_invalid_python_code(self):
        code = "if True print('Hello')"

        with self.assertRaises(SyntaxError):
            validate_python_code(code)

    def test_valid_function(self):
        code = """
def add(a, b):
    return a + b
"""
        self.assertTrue(validate_python_code(code))


if __name__ == "__main__":
    unittest.main()
