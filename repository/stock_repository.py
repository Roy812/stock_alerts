import os
from supabase import create_client, Client
from datetime import datetime, date
from typing import Sequence, TypedDict


class Stock(TypedDict):
    ticker: str
    company_name: str
    category: str
    price: float

def create_supabase_client():
    sb_url = os.environ.get("SUPABASE_URL")
    sb_key = os.environ.get("SUPABASE_KEY")
    sb_client: Client = create_client(sb_url, sb_key)
    print("Supabase client created successfully!")
    return sb_client 

def add_stocks(stocks: Sequence[Stock]):
    if not stocks:
        raise ValueError("At least one stock is required")
    
    print("Adding stocks:", stocks)
    now = datetime.now().isoformat()
    data = [
        {
            **stock,
            "created_at": now,
            "updated_at": now
        }
        for stock in stocks
    ]
    if create_supabase_client().table("stock").insert(data).execute():
        print("Inserted stocks:", data)
    else:
        print("Unable to insert stocks:", data)

def get_stocks(tickers: Sequence[str]):
    if not tickers:
        return []
    response = create_supabase_client().table("stock").select("*").in_("ticker", list(tickers)).execute()
    return response.data

def get_all_stocks():
    response = create_supabase_client().table("stock").select("*").execute()
    return response.data

def update_stocks(stocks: Sequence[Stock]):
    if stocks is None or len(stocks) == 0:
        raise ValueError("At least one stock is required")

    for stock in stocks:
        data = {
            **stock,
            "updated_at": datetime.now().isoformat()
        }
        
        if create_supabase_client().table("stock").update(data).eq("ticker", stock["ticker"]).execute():
            print("Updated stock:", stock)
        else:
            print("Unable to update stock:", stock)
   

def delete_stocks(tickers: Sequence[str]):
    if not tickers:
        raise ValueError("At least one ticker is required")

    if create_supabase_client().table("stock").delete().in_("ticker", list(tickers)).execute():
        print("Deleted stocks with tickers:", list(tickers))
    else:
        print("Unable to delete stocks with tickers:", list(tickers))
