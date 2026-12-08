import unittest
from unittest.mock import Mock, patch, call

from google.genai import errors
from main import generate_response_with_retry


class TestRetryLogic(unittest.TestCase):

    @patch("main.time.sleep")
    def test_retries_twice_then_succeeds(self, mock_sleep):

        client = Mock()

        client.models.generate_content.side_effect = [
            errors.APIError(503, {"message": "Server overloaded"}),
            errors.APIError(503, {"message": "Server overloaded"}),
            Mock(text="DUM-E response received!")
        ]

        result = generate_response_with_retry(
            client,
            [],
            "Test instructions"
        )

        self.assertEqual(result, "DUM-E response received!")

        self.assertEqual(
            client.models.generate_content.call_count,
            3
        )

        mock_sleep.assert_has_calls([
            call(2),
            call(4)
        ])

    @patch("main.time.sleep")
    def test_non_retryable_error(self, mock_sleep):

        client = Mock()

        client.models.generate_content.side_effect = (
            errors.APIError(400, {"message": "Bad request"})
        )

        with self.assertRaises(errors.APIError):
            generate_response_with_retry(
                client,
                [],
                "Test instructions"
            )

        self.assertEqual(
            client.models.generate_content.call_count,
            1
        )

        mock_sleep.assert_not_called()

    @patch("main.time.sleep")
    def test_failure_after_all_retries(self, mock_sleep):

        client = Mock()

        client.models.generate_content.side_effect = [
            errors.APIError(503, {"message": "Server overloaded"}),
            errors.APIError(503, {"message": "Server overloaded"}),
            errors.APIError(503, {"message": "Server overloaded"})
        ]

        with self.assertRaises(errors.APIError):
            generate_response_with_retry(
                client,
                [],
                "Test instructions"
            )

        self.assertEqual(
            client.models.generate_content.call_count,
            3
        )

        mock_sleep.assert_has_calls([
            call(2),
            call(4)
        ])


if __name__ == "__main__":
    unittest.main()