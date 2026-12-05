import unittest
from unittest.mock import MagicMock, patch

from company_news import CompanyNews
from repository import company_news_repository as repo


class CompanyNewsRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.client = MagicMock()
        self.table = self.client.table.return_value

    def test_add_company_news_inserts_schema_fields(self):
        expected_rows = [{"company_news_id": 1, "ticker": "AAPL"}]
        self.table.insert.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.add_company_news(
                "AAPL",
                CompanyNews(
                    source_name="The Motley Fool",
                    title="Apple hits an all-time high",
                    summary="Apple shares rose.",
                    sentiment="pos",
                    impact_score="7.2/10",
                    url="https://example.com/article",
                ),
            )

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("company_news")
        self.table.insert.assert_called_once_with(
            {
                "ticker": "AAPL",
                "source_name": "The Motley Fool",
                "title": "Apple hits an all-time high",
                "summary": "Apple shares rose.",
                "sentiment": "pos",
                "impact_score": 7.2,
                "url": "https://example.com/article",
            }
        )

    def test_get_company_news_filters_by_ticker(self):
        expected_rows = [{"ticker": "AAPL"}]
        query = self.table.select.return_value
        query.eq.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.get_company_news("AAPL")

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("company_news")
        self.table.select.assert_called_once_with("*")
        query.eq.assert_called_once_with("ticker", "AAPL")

    def test_get_company_news_without_ticker_returns_all_rows(self):
        expected_rows = [{"ticker": "AAPL"}, {"ticker": "MU"}]
        self.table.select.return_value.execute.return_value.data = expected_rows

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.get_company_news()

        self.assertEqual(result, expected_rows)
        self.table.select.return_value.eq.assert_not_called()

    def test_update_company_news_updates_by_id(self):
        updates = {"sentiment": "neg", "impact_score": 4}
        expected_rows = [{"company_news_id": 5, **updates}]
        self.table.update.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.update_company_news(5, updates)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("company_news")
        self.table.update.assert_called_once_with(updates)
        self.table.update.return_value.eq.assert_called_once_with(
            "company_news_id", 5
        )

    def test_delete_company_news_deletes_by_id(self):
        expected_rows = [{"company_news_id": 5}]
        self.table.delete.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.delete_company_news(5)

        self.assertEqual(result, expected_rows)
        self.client.table.assert_called_once_with("company_news")
        self.table.delete.return_value.eq.assert_called_once_with(
            "company_news_id", 5
        )

    def test_add_company_news_rejects_non_numeric_impact_score(self):
        with self.assertRaises(ValueError):
            repo.add_company_news(
                "AAPL",
                CompanyNews(
                    source_name="The Motley Fool",
                    title="Title",
                    summary="Summary",
                    sentiment="pos",
                    impact_score="not-a-score/10",
                    url="https://example.com/article",
                ),
            )

    def test_update_company_news_parses_formatted_impact_score(self):
        expected_rows = [{"company_news_id": 5, "impact_score": 7.2}]
        self.table.update.return_value.eq.return_value.execute.return_value.data = (
            expected_rows
        )

        with patch.object(repo, "create_supabase_client", return_value=self.client):
            result = repo.update_company_news(5, {"impact_score": "7.2/10"})

        self.assertEqual(result, expected_rows)
        self.table.update.assert_called_once_with({"impact_score": 7.2})

    def test_update_company_news_rejects_generated_fields(self):
        with self.assertRaises(ValueError):
            repo.update_company_news(5, {"created_at": "2026-11-24"})

    def test_update_company_news_rejects_empty_updates(self):
        with self.assertRaises(ValueError):
            repo.update_company_news(5, {})
