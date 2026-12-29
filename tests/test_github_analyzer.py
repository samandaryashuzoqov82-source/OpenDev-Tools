
import sys
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from github_analyzer import analyze_repository


class TestGitHubAnalyzer(unittest.TestCase):

    @patch("github_analyzer.requests.get")
    @patch("builtins.input")
    @patch("builtins.print")
    def test_successful_repository_lookup(
        self, mock_print, mock_input, mock_get
    ):
        mock_input.side_effect = [
            "test-user",
            "test-repo"
        ]

        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "full_name": "test-user/test-repo",
            "description": "Test project",
            "stargazers_count": 10,
            "forks_count": 2,
            "open_issues_count": 1,
            "language": "Python",
            "html_url": "https://github.com/test-user/test-repo"
        }

        mock_get.return_value = response

        analyze_repository()

        mock_get.assert_called_once()
        response.raise_for_status.assert_called_once()


if __name__ == "__main__":
    unittest.main()
