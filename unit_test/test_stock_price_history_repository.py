import unittest
from datetime import datetime
from unittest.mock import MagicMock, patch

from repository import stock_price_history_repository as repo


class StockPriceHistoryRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.client = MagicMock()
        self.table = self.client.table.return_value

    def test_add_stock_price_history_inserts_price_and_volume(self):
        expected_rows = [{"ticker": "MU", "price": 100.0, "volume": 250}]
        self.table.insert.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.add_stock_price_history("MU", 100.0, 250)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_price_history")
        self.table.insert.assert_called_once_with(
            {"ticker": "MU", "price": 100.0, "volume": 250}
        )

    def test_get_stock_price_history_filters_by_ticker(self):
        expected_rows = [{"ticker": "MU", "volume": 250}]
        self.table.select.return_value.eq.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.get_stock_price_history("MU")

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_price_history")
        self.table.select.assert_called_once_with("*")
        self.table.select.return_value.eq.assert_called_once_with("ticker", "MU")

    def test_update_stock_price_history_filters_by_id(self):
        expected_rows = [{"stock_price_history_id": 5, "price": 101.0}]
        self.table.update.return_value.eq.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.update_stock_price_history(5, 101.0)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_price_history")
        self.table.update.assert_called_once_with({"price": 101.0})
        self.table.update.return_value.eq.assert_called_once_with(
            "stock_price_history_id", 5
        )

    def test_delete_stock_price_history_filters_by_ticker(self):
        expected_rows = [{"ticker": "MU"}]
        self.table.delete.return_value.eq.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.delete_stock_price_history("MU")

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_price_history")
        self.table.delete.return_value.eq.assert_called_once_with("ticker", "MU")

    def test_delete_stock_price_history_from_30_days_ago_filters_ticker_and_created_at(self):
        expected_rows = [{"ticker": "MU", "created_at": "2026-10-15T12:00:00"}]
        query = self.table.delete.return_value
        query.eq.return_value.gte.return_value.lt.return_value.execute.return_value.data = (
            expected_rows
        )

        with (
            patch.object(repo, "create_supabase_client", return_value=self.client),
            patch.object(repo, "datetime") as datetime_mock,
        ):
            datetime_mock.now.return_value = datetime(2026, 11, 14, 12, 0)
            result = repo.delete_stock_price_history_from_30_days_ago("MU")

        self.assertEqual(result, expected_rows)
        query.eq.assert_called_once_with("ticker", "MU")
        query.eq.return_value.gte.assert_called_once_with(
            "created_at", "2026-10-15"
        )
        query.eq.return_value.gte.return_value.lt.assert_called_once_with(
            "created_at", "2026-10-16"
        )

    def test_delete_stock_price_history_from_30_days_ago_rejects_empty_ticker(self):
        with self.assertRaises(ValueError):
            repo.delete_stock_price_history_from_30_days_ago("")

        self.client.table.assert_not_called()
