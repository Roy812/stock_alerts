import unittest
from datetime import time
from unittest.mock import MagicMock, patch

from ntfy import ntfy


class PremarketNtfyTests(unittest.TestCase):
    @patch.object(ntfy.requests, "post")
    @patch.object(ntfy.requests, "get")
    @patch.object(ntfy.stock_repository, "get_all_stocks")
    def test_premarket_ntfy_checks_every_stock(
        self, get_all_stocks, get_request, post_request
    ):
        get_all_stocks.return_value = [{"ticker": "AAPL"}, {"ticker": "MU"}]
        responses = []

        def response_for_ticker(*args, **kwargs):
            ticker = kwargs["params"]["symbols"]
            response = MagicMock()
            response.json.return_value = {
                "bars": {ticker: [{"c": 100.0, "t": "2026-11-29T13:30:00Z"}]}
            }
            responses.append(response)
            return response

        get_request.side_effect = response_for_ticker
        mocked_datetime = MagicMock()
        now = MagicMock()
        now.time.return_value = time(9, 0)
        now.date.return_value.strftime.return_value = "2026-11-29"
        now.strftime.return_value = "2026-11-29 09:00:00"
        mocked_datetime.now.return_value = now

        with patch.object(ntfy, "datetime", mocked_datetime):
            ntfy.premarket_ntfy()

        self.assertEqual(get_request.call_count, 2)
        self.assertEqual(post_request.call_count, 3)
        self.assertEqual(
            [call.kwargs["params"]["symbols"] for call in get_request.call_args_list],
            ["AAPL", "MU"],
        )
        self.assertEqual(
            [
                call.kwargs["data"].split(":")[0]
                for call in post_request.call_args_list[1:]
            ],
            ["AAPL", "MU"],
        )
        for response in responses:
            response.raise_for_status.assert_called_once_with()
