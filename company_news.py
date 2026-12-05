import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CompanyNews:
    source_name: str
    title: str
    summary: str
    impact_score: str
    sentiment: str
    url: str


def main() -> None:
    from dotenv import load_dotenv
    from repository.company_news_repository import add_company_news

    project_root = Path(__file__).resolve().parent
    load_dotenv(project_root / ".env")

    file_path = (
        Path.home()
        / "Library"
        / "Mobile Documents"
        / "com~apple~CloudDocs"
        / "CompanyNews"
        / "Company_news_2026-11-23.txt"
    )

    text = file_path.read_text(encoding="utf-8")
    data = json.loads(text)

    for entry in data:
        ticker = entry.get("ticker")
        date = entry.get("date")
        for source in entry.get("sources"):
            source_name = source.get("source_name")
            for article in source.get("articles", []):
                company_news_article = CompanyNews(
                    source_name=source_name,
                    title=article.get("title"),
                    summary=article.get("summary"),
                    sentiment=article.get("sentiment"),
                    impact_score=article.get("impact_score"),
                    url=article.get("url"),
                )
                print(company_news_article)
                # add_company_news(ticker, company_news_article)

if __name__ == "__main__":
    main()
