import unittest

from webscraper.webscraper import (
    analyze_ionq_article,
    parse_ionq_article,
    parse_ionq_news,
)


class IonQNewsScraperTests(unittest.TestCase):
    def test_parse_ionq_news_extracts_recent_announcement(self):
        html = """
        <a class="resources-card" href="/news/example-announcement">
            <h3>Example announcement</h3>
            <div item="date">2026-11-05</div>
        </a>
        """

        articles = parse_ionq_news(html)

        self.assertEqual(
            articles,
            [
                {
                    "title": "Example announcement",
                    "date": "2026-11-05",
                    "url": "https://www.ionq.com/news/example-announcement",
                }
            ],
        )

    def test_parse_ionq_news_rejects_unrecognized_page_structure(self):
        with self.assertRaisesRegex(ValueError, "No IonQ news articles found"):
            parse_ionq_news("<html><body>No articles</body></html>")

    def test_parse_ionq_article_extracts_body_text(self):
        html = """
        <div class="body-rich-text w-richtext">
            <p>IonQ announced an update.</p>
            <p>It includes <strong>new capabilities</strong>.</p>
        </div>
        """

        body = parse_ionq_article(html)

        self.assertEqual(
            body,
            "IonQ announced an update. It includes new capabilities.",
        )

    def test_parse_ionq_article_rejects_missing_body(self):
        with self.assertRaisesRegex(ValueError, "No IonQ article body found"):
            parse_ionq_article("<html><body>No article body</body></html>")

    def test_parse_ionq_article_rejects_empty_body(self):
        with self.assertRaisesRegex(ValueError, "IonQ article body is empty"):
            parse_ionq_article('<div class="body-rich-text w-richtext"></div>')

    def test_analyze_ionq_article_reports_positive_signals_without_topics(self):
        analysis = analyze_ionq_article(
            "IonQ reports record revenue and a new partnership for quantum networking."
        )

        self.assertEqual(analysis["tone"], "positive")
        self.assertEqual(analysis["positive_signals"], ["record revenue", "partnership"])
        self.assertNotIn("topics", analysis)

    def test_analyze_ionq_article_reports_mixed_signals(self):
        analysis = analyze_ionq_article(
            "IonQ reports revenue growth but also delayed a planned deployment."
        )

        self.assertEqual(analysis["tone"], "mixed")
        self.assertEqual(analysis["positive_signals"], ["revenue growth"])
        self.assertEqual(analysis["negative_signals"], ["delayed"])

    def test_analyze_ionq_article_rejects_empty_body(self):
        with self.assertRaisesRegex(ValueError, "article body cannot be empty"):
            analyze_ionq_article("  ")
