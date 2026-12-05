import os
from typing import TypedDict

from supabase import Client, create_client

from company_news import CompanyNews


class CompanyNewsUpdate(TypedDict, total=False):
    ticker: str
    source_name: str | None
    title: str | None
    summary: str | None
    sentiment: str | None
    impact_score: str | int | float | None
    url: str | None


def create_supabase_client() -> Client:
    sb_url = os.environ.get("SUPABASE_URL")
    sb_key = os.environ.get("SUPABASE_KEY")
    if not sb_url or not sb_key:
        raise ValueError("SUPABASE_URL and SUPABASE_KEY must be configured")
    return create_client(sb_url, sb_key)


def add_company_news(ticker: str, article: CompanyNews) -> list[dict]:
    if not ticker:
        raise ValueError("A ticker is required")

    data = {
        "ticker": ticker,
        "source_name": article.source_name,
        "title": article.title,
        "summary": article.summary,
        "sentiment": article.sentiment,
        "impact_score": float(article.impact_score.removesuffix("/10")),
        "url": article.url,
    }
    response = create_supabase_client().table("company_news").insert(data).execute()
    return response.data


def get_company_news(ticker: str | None = None) -> list[dict]:
    if ticker == "":
        return []
    query = create_supabase_client().table("company_news").select("*")
    if ticker is not None:
        query = query.eq("ticker", ticker)
    response = query.execute()
    return response.data


def update_company_news(
    company_news_id: int, updates: CompanyNewsUpdate
) -> list[dict]:
    if company_news_id <= 0:
        raise ValueError("A valid company news ID is required")
    if not updates:
        raise ValueError("At least one company news field is required")
    if "ticker" in updates and not updates["ticker"]:
        raise ValueError("A ticker is required")

    allowed_fields = {
        "ticker",
        "source_name",
        "title",
        "summary",
        "sentiment",
        "impact_score",
        "url",
    }
    if not set(updates).issubset(allowed_fields):
        raise ValueError("Unsupported company news field")

    update_data = dict(updates)
    if "impact_score" in update_data:
        impact_score = update_data["impact_score"]
        if isinstance(impact_score, str):
            update_data["impact_score"] = float(impact_score.removesuffix("/10"))

    response = (
        create_supabase_client()
        .table("company_news")
        .update(update_data)
        .eq("company_news_id", company_news_id)
        .execute()
    )
    return response.data


def delete_company_news(company_news_id: int) -> list[dict]:
    if company_news_id <= 0:
        raise ValueError("A valid company news ID is required")

    response = (
        create_supabase_client()
        .table("company_news")
        .delete()
        .eq("company_news_id", company_news_id)
        .execute()
    )
    return response.data