# py: use unittest.mock to simulate an external API call without making a real request

import unittest
from unittest.mock import patch, MagicMock
import requests


def fetch_json(url: str) -> dict:
    """Fetch JSON data from a URL."""
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


class TestFetchJson(unittest.TestCase):
    @patch("requests.get")
    def test_fetch_json_success(self, mock_get):
        # Arrange: configure the mock response
        mock_response = MagicMock()
        mock_response.json.return_value = {"message": "ok"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        # Act
        data = fetch_json("http://fake-url.com")

        # Assert
        self.assertEqual(data, {"message": "ok"})
        mock_get.assert_called_once_with("http://fake-url.com")

    @patch("requests.get")
    def test_fetch_json_error(self, mock_get):
        # Arrange: simulate an HTTP error
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = requests.HTTPError("404 Not Found")
        mock_get.return_value = mock_response

        # Act + Assert
        with self.assertRaises(requests.HTTPError):
            fetch_json("http://fake-url.com")


if __name__ == "__main__":
    unittest.main()

