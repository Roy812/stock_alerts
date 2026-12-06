import os

from pathlib import Path
from time import sleep
from dotenv import load_dotenv

project_root = Path(__file__).resolve().parents[1]
load_dotenv(project_root / ".env")

from datetime import date, datetime, timedelta
from repository import stock_repository, stock_price_history_repository

import finnhub
import requests

# TODO: Refactor this method to get values open / high / low from Tiingo.
def get_daily_volume(ticker: str, date: str):
    api_key = os.environ.get("TIINGO_API_KEY")
    if not api_key:
        raise ValueError("TIINGO_API_KEY is not configured")

    url = f"https://api.tiingo.com/tiingo/daily/{ticker}/prices"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Token {api_key}",
    }

    for attempt in range(3):
        try:
            response = requests.get(
                url,
                params={"startDate": date},
                headers=headers,
                timeout=15,
            )
            response.raise_for_status()
            payload = response.json()
            break
        except requests.RequestException as error:
            status_code = (
                error.response.status_code
                if isinstance(error, requests.HTTPError) and error.response
                else None
            )
            retryable = (
                isinstance(error, (requests.ConnectionError, requests.Timeout))
                or status_code == 429
                or (status_code is not None and status_code >= 500)
            )
            if not retryable or attempt == 2:
                raise

            delay = 2**attempt
            print(
                f"Tiingo request failed for {ticker}; "
                f"retrying in {delay}s (attempt {attempt + 2}/3): {error}"
            )
            sleep(delay)

    volume = 0
    if len(payload) == 0:
        print("No data returned from Tiingo API for today.")
    else:
        volume = payload[0].get("volume")
    return volume

try:
    requests.post("https://ntfy.sh/stock_alerts", data="Started stock price history wf on: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    stocks = stock_repository.get_all_stocks()
    finnhub_client = finnhub.Client(api_key=os.environ.get("FINNHUB_API"))

    for stock in stocks:
        ticker = stock["ticker"]
        print(f"Fetching price history for {ticker}...")

        # FINNHUB API call to get the current stock price after close
        quote_data = finnhub_client.quote(ticker)
        close_price = float(quote_data.get("c"))

        # TIINGO API call to get the daily close price and volume for the stock
        volume = get_daily_volume(ticker, date.today().strftime("%Y-%m-%d"))

        # TODO: Add open / high / low params
        stock_price_history_repository.add_stock_price_history(ticker, close_price, volume)
        print(f"Added price history for {ticker}: price: {close_price} volume: {volume}")

        # stock_price_history_repository.delete_stock_price_history_from_30_days_ago(ticker)

    requests.post("https://ntfy.sh/stock_alerts", data="Stock price history updated successfully")
except Exception as error:
    requests.post("https://ntfy.sh/stock_alerts", data="Failed to update stock price history")
    raise RuntimeError("Failed to update stock price history") from error
