import os
from datetime import datetime, time

import requests

from repository import stock_repository


def premarket_ntfy() -> None:
    # NL
    # if datetime.now().time() < time(15, 30):
    # GIT (GMT+1) / 1 hour ealier than NL
    if datetime.now().time() < time(14, 30):
        requests.post(
            "https://ntfy.sh/stock_alerts",
            data="Started pre market ntfy workflow at: "
            + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )

        # ALPACA - HISTORICAL BARS
        today = datetime.now().date().strftime("%Y-%m-%d")
        headers = {
            "accept": "application/json",
            "APCA-API-KEY-ID": os.environ.get("ALPACA_API_KEY"),
            "APCA-API-SECRET-KEY": os.environ.get("ALPACA_SECRET_KEY"),
        }

        # for stock in stock_repository.get_all_stocks():
        #     ticker = stock["ticker"]
        #     try:
        #         response = requests.get(
        #             "https://data.alpaca.markets/v2/stocks/bars",
        #             params={
        #                 "symbols": ticker,
        #                 "timeframe": "30min",
        #                 "limit": 1000,
        #                 "adjustment": "raw",
        #                 "feed": "sip",
        #                 "sort": "asc",
        #             },
        #             headers=headers,
        #             timeout=15,
        #         )
        #         response.raise_for_status()
        #         payload = response.json()
        #     except requests.RequestException as error:
        #         print(f"Alpaca request failed for {ticker}: {error}")
        #         continue

        #     bars = payload.get("bars") or {}
        #     stock_bars = bars.get(ticker) or []

        #     if stock_bars:
        #         stock_data = stock_bars[-1]
        #         print(ticker, stock_data.get("c"), "on", stock_data.get("t"))
        #         requests.post(
        #             "https://ntfy.sh/stock_alerts",
        #             data=f"{ticker}: {stock_data.get('c')} on "
        #             f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        #         )
        #     else:
        #         print(
        #             f"No stock data available for {ticker} on {today} "
        #             "at the requested time"
        #         )



def get_latest_rsi_for_stocks() -> dict[str, float]:
    stocks = stock_repository.get_all_stocks()
    tickers = [stock["ticker"] for stock in stocks]
    if not tickers:
        return {}

    url = "https://api.twelvedata.com/rsi"
    interval = "1day" if datetime.now().time() >= time(21, 00) else "4h"
    params = {
        "symbol": ",".join(tickers),
        "interval": interval,
        "time_period": 14,
        "outputsize": 1,
        "apikey": os.environ.get("TWELVE_DATA_API_KEY"),
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    response_data = response.json()

    if response_data.get("status") == "error":
        raise RuntimeError(
            f"Twelve Data RSI request failed: {response_data.get('message', response_data)}"
        )

    rsi_by_ticker: dict[str, float] = {}
    for ticker in tickers:
        ticker_data = response_data.get(ticker)
        if not isinstance(ticker_data, dict) or ticker_data.get("status") != "ok":
            raise RuntimeError(
                f"Twelve Data did not return RSI for {ticker}: {ticker_data}"
            )

        values = ticker_data.get("values")
        if not values:
            raise RuntimeError(f"Twelve Data returned no RSI values for {ticker}")
        rsi_by_ticker[ticker] = float(values[0]["rsi"])

    return rsi_by_ticker


if __name__ == "__main__":
    # if os.environ.get("PRE_MARKET_MODE") == "ON":
    # premarket_ntfy()
    # requests.post("https://ntfy.sh/stock_alerts", data=f"Test run on {datetime.now().time()}")

    ticker_alerts = []
    for ticker, rsi in get_latest_rsi_for_stocks().items():
        print(f"{ticker}: {rsi}")
        if rsi < 30:
            ticker_alerts.append((ticker, rsi))

    print(f"Ticker alerts: {ticker_alerts}")
    requests.post("https://ntfy.sh/stock_alerts", data=f"Ticker alerts RSI: {ticker_alerts}")
    
