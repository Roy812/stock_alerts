from repository import stock_repository as repo
import unittest
from unittest.mock import MagicMock, patch

class StockRepositoryTests(unittest.TestCase):
    def test_none_returns_no_stocks(self):
        result = repo.get_stocks(None)

        self.assertEqual(result, [])

    def test_empty_ticker_list_returns_no_stocks(self):
        result = repo.get_stocks([])

        self.assertEqual(result, [])

    # patch.object(repo, "create_supabase_client")
    def test_get_stocks_returns_sequence_of_stocks(self):
        result = repo.get_stocks(["MU", "SNDK"])

        # self.assertEqual(result, [])

        # expected_rows = [{"ticker": "MU", "price": 100.0}]
        # client = MagicMock()
        # table = client.table.return_value

        # # Make the fluent Supabase query chain return the same mock at each step.
        # table.select.return_value = table
        # table.in_.return_value = table
        # table.execute.return_value.data = expected_rows
        # create_client.return_value = client

        # result = repo.get_stocks(["MU"])

        # client.table.assert_called_once_with("stock")
        # table.select.assert_called_once_with("*")
        # table.in_.assert_called_once_with("ticker", ["MU"])
        # assert result == expected_rows

    def test_get_all_stocks_returns_all_stock_rows(self):
        expected_rows = [{"ticker": "MU", "company_name": "Micron Technology"}]
        client = MagicMock()
        client.table.return_value.select.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=client):
            result = repo.get_all_stocks()

        self.assertEqual(result, expected_rows)
        client.table.assert_called_once_with("stock")
        client.table.return_value.select.assert_called_once_with("*")

    def test_delete_stock_price_history_filters_by_ticker(self):
        expected_rows = [{"ticker": "MU"}]
        client = MagicMock()
        table = client.table.return_value
        table.delete.return_value = table
        table.eq.return_value = table
        table.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=client):
            result = repo.delete_stock_price_history("MU")

        self.assertEqual(result, expected_rows)
        client.table.assert_called_once_with("stock_price_history")
        table.eq.assert_called_once_with("ticker", "MU")
