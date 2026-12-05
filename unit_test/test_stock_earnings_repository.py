import unittest
from unittest.mock import MagicMock, patch

from repository import stock_earnings_repository as repo


class StockEarningsRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.client = MagicMock()
        self.table = self.client.table.return_value

    def test_add_stock_earnings_inserts_earnings_fields(self):
        expected_rows = [{"ticker": "MU", "date": "2026-11-07"}]
        self.table.insert.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.add_stock_earnings("MU", "2026-11-07")

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_earnings")
        self.table.insert.assert_called_once_with(
            {
                "ticker": "MU",
                "date": "2026-11-07",
                "revenue_estimated": None,
                "revenue_actual": None,
                "eps_estimated": None,
                "eps_actual": None,
            }
        )

    def test_get_stock_earnings_filters_by_ticker(self):
        expected_rows = [{"ticker": "MU", "eps_actual": 2}]
        self.table.select.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.get_stock_earnings("MU")

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_earnings")
        self.table.select.assert_called_once_with("*")
        self.table.select.return_value.eq.assert_called_once_with("ticker", "MU")

    def test_get_stock_earnings_filters_by_ticker_and_date(self):
        expected_rows = [{"ticker": "MU", "date": "2026-11-07"}]
        query = self.table.select.return_value
        query.eq.return_value.eq.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.get_stock_earnings("MU", "2026-11-07")

        self.assertEqual(result, expected_rows)
        query.eq.assert_called_once_with("ticker", "MU")
        query.eq.return_value.eq.assert_called_once_with("date", "2026-11-07")

    def test_update_stock_earnings_filters_by_id(self):
        updates = {"revenue_actual": 250}
        expected_rows = [{"stock_earnings_id": 5, "revenue_actual": 250}]
        self.table.update.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.update_stock_earnings(5, updates)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_earnings")
        self.table.update.assert_called_once_with(updates)
        self.table.update.return_value.eq.assert_called_once_with(
            "stock_earnings_id", 5
        )

    def test_delete_stock_earnings_filters_by_id(self):
        expected_rows = [{"stock_earnings_id": 5}]
        self.table.delete.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.delete_stock_earnings(5)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("stock_earnings")
        self.table.delete.return_value.eq.assert_called_once_with(
            "stock_earnings_id", 5
        )

    def test_get_stock_earnings_without_ticker_returns_empty_list(self):
        self.assertEqual(repo.get_stock_earnings(""), [])
        self.client.table.assert_not_called()

    def test_update_stock_earnings_rejects_empty_update(self):
        with self.assertRaises(ValueError):
            repo.update_stock_earnings(5, {})

    def test_update_stock_earnings_rejects_generated_fields(self):
        with self.assertRaises(ValueError):
            repo.update_stock_earnings(5, {"created_at": "2026-11-07"})
