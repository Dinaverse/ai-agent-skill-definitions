import unittest
from unittest.mock import Mock, patch

import requests

import ollama_suite


class OllamaSuiteTests(unittest.TestCase):
    @patch("ollama_suite.requests.post")
    def test_query_uses_bounded_timeout_and_returns_response(self, post):
        response = Mock()
        response.json.return_value = {"response": "local answer"}
        post.return_value = response

        self.assertEqual(ollama_suite.query_mistral("hello"), "local answer")
        post.assert_called_once()
        self.assertEqual(post.call_args.kwargs["timeout"], 30)
        response.raise_for_status.assert_called_once_with()

    @patch("ollama_suite.requests.post", side_effect=requests.Timeout("timed out"))
    def test_query_reports_timeout(self, _post):
        self.assertIn("Error connecting to Ollama", ollama_suite.query_mistral("hello"))

    @patch("ollama_suite.requests.post")
    def test_query_reports_http_failure(self, post):
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError("503")
        post.return_value = response
        self.assertIn("Error connecting to Ollama", ollama_suite.query_mistral("hello"))


if __name__ == "__main__":
    unittest.main()
