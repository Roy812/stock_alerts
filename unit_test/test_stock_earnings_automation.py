import unittest
from datetime import date
from unittest.mock import MagicMock, patch

from automation import stock_earnings


class StockEarningsAutomationTests(unittest.TestCase):
    @patch.object(stock_earnings.stock_earnings_repository, "update_stock_earnings")
    @patch.object(stock_earnings.stock_earnings_repository, "add_stock_earnings")
    @patch.object(stock_earnings.stock_earnings_repository, "get_stock_earnings")
    def test_save_earnings_updates_existing_ticker_and_date(
        self, get_stock_earnings, add_stock_earnings, update_stock_earnings
    ):
        get_stock_earnings.return_value = [
            {
                "stock_earnings_id": 12,
                "ticker": "MU",
                "date": "2026-11-10",
            }
        ]

        result = stock_earnings.save_earnings_event(
            {
                "symbol": "MU",
                "date": "2026-11-10",
                "revenueEstimated": 100,
                "revenueActual": 110,
                "epsEstimated": 2,
                "epsActual": 3,
            }
        )

        self.assertEqual(result, "updated")
        get_stock_earnings.assert_called_once_with(
            ticker="MU", date="2026-11-10"
        )
        add_stock_earnings.assert_not_called()
        update_stock_earnings.assert_called_once_with(
            stock_earnings_id=12,
            updates={
                "revenue_estimated": 100,
                "revenue_actual": 110,
                "eps_estimated": 2,
                "eps_actual": 3,
            },
        )

    @patch.object(stock_earnings.stock_earnings_repository, "add_stock_earnings")
    @patch.object(stock_earnings.stock_earnings_repository, "get_stock_earnings")
    def test_save_earnings_inserts_when_ticker_and_date_are_not_found(
        self, get_stock_earnings, add_stock_earnings
    ):
        get_stock_earnings.return_value = []

        result = stock_earnings.save_earnings_event(
            {
                "symbol": "MU",
                "date": "2026-11-10",
                "revenueEstimated": 100,
                "revenueActual": 110,
                "epsEstimated": 2,
                "epsActual": 3,
            }
        )

        self.assertEqual(result, "inserted")
        add_stock_earnings.assert_called_once_with(
            ticker="MU",
            date="2026-11-10",
            revenue_estimated=100,
            revenue_actual=110,
            eps_estimated=2,
            eps_actual=3,
        )

    def test_current_month_date_range_uses_first_and_last_day(self):
        result = stock_earnings.current_month_date_range(date(2026, 11, 7))

        self.assertEqual(result, ("2026-11-01", "2026-11-30"))

    def test_current_month_date_range_handles_december(self):
        result = stock_earnings.current_month_date_range(date(2026, 12, 15))

        self.assertEqual(result, ("2026-12-01", "2026-12-31"))

    @patch.object(stock_earnings.stock_repository, "get_all_stocks")
    @patch.object(stock_earnings.requests, "get")
    def test_get_earnings_fetches_and_filters_by_tracked_tickers(
        self, get_request, get_all_stocks
    ):
        response = MagicMock()
        response.json.return_value = [
            {"symbol": "MU", "date": "2026-11-10"},
            {"symbol": "NVDA", "date": "2026-11-11"},
        ]
        get_request.return_value = response
        get_all_stocks.return_value = [{"ticker": "mu"}]

        with patch.dict("os.environ", {"FMP_API_KEY": "test-key"}):
            result = stock_earnings.get_earnings("2026-11-01", "2026-11-30")

        self.assertEqual(result, [{"symbol": "MU", "date": "2026-11-10"}])
        get_request.assert_called_once_with(
            "https://financialmodelingprep.com/stable/earnings-calendar",
            params={
                "from": "2026-11-01",
                "to": "2026-11-30",
                "apikey": "test-key",
            },
            timeout=15,
        )
        response.raise_for_status.assert_called_once_with()
        get_all_stocks.assert_called_once_with()
