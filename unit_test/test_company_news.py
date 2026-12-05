import unittest

from company_news import CompanyNews


class CompanyNewsTests(unittest.TestCase):
    def test_article_stores_news_fields(self):
        article = CompanyNews(
            source_name="The Motley Fool",
            title=(
                "Apple Hit an All-Time High While AI Stocks Sold Off. "
                "Here's the Big Tech Stock I'd Buy."
            ),
            summary=(
                "Apple shares traded around $348.73 (+1.80% intraday) with a "
                "roughly $4.98 trillion market cap as investors rewarded its "
                "capital discipline over heavy AI spending, while noting its "
                "premium forward earnings valuation relative to peers."
            ),
            url=(
                "https://www.fool.com/investing/2026/11/23/"
                "apple-hit-an-all-time-high-while-ai-stocks-sold-off-here-s-the-big-tech-stock-i-d-buy/"
            ),
            impact_score="7.2/10",
            sentiment="pos",
        )

        self.assertEqual(article.impact_score, "7.2/10")
        self.assertEqual(article.sentiment, "pos")
