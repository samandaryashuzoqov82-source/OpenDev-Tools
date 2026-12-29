
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from security_scanner import scan_project


class TestSecurityScanner(unittest.TestCase):

    @patch("security_scanner.input", return_value="")
    @patch("security_scanner.print")
    def test_detects_api_key(self, mock_print, mock_input):
        with tempfile.TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)
            source_file = project / "example.py"

            source_file.write_text(
                'api_key = "EXAMPLE_SECRET_KEY_12345"\n',
                encoding="utf-8"
            )

            with patch("security_scanner.Path", return_value=project):
                scan_project()

            output = " ".join(
                str(call.args[0])
                for call in mock_print.call_args_list
                if call.args
            )

            self.assertIn("API key", output)

    @patch("security_scanner.input", return_value="")
    @patch("security_scanner.print")
    def test_no_secret_in_clean_project(
        self, mock_print, mock_input
    ):
        with tempfile.TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)
            source_file = project / "clean.py"

            source_file.write_text(
                "print('Hello World')\n",
                encoding="utf-8"
            )

            with patch("security_scanner.Path", return_value=project):
                scan_project()

            output = " ".join(
                str(call.args[0])
                for call in mock_print.call_args_list
                if call.args
            )

            self.assertIn("shubhali maxfiy", output)


if __name__ == "__main__":
    unittest.main()
