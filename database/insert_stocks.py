import constants

from repository.stock_repository import add_stocks


def insert_ai_tech_stocks() -> None:
    add_stocks(
        [
            {"ticker": "META", "company_name": "Meta Platforms, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "GOOGL", "company_name": "Alphabet Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "AMZN", "company_name": "Amazon.com, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "MSFT", "company_name": "Microsoft Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},

            {"ticker": "AMD", "company_name": "Advanced Micro Devices, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},
            {"ticker": "NVDA", "company_name": "NVIDIA Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},

            {"ticker": "MU", "company_name": "Micron Technology", "price": 0.00, "category": constants.STOCK_CATEGORY_MEMORY_ID},
            {"ticker": "SNDK", "company_name": "Sandisk Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_MEMORY_ID},

            {"ticker": "STX", "company_name": "Seagate Technology Holdings", "price": 0.00, "category": constants.STOCK_CATEGORY_STORAGE_ID},
            {"ticker": "WDC", "company_name": "Western Digital Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_STORAGE_ID},

            {"ticker": "NBIS", "company_name": "Nebius Group N.V.", "price": 0.00, "category": constants.STOCK_CATEGORY_NEOCLOUDS_ID},
            {"ticker": "CRWV", "company_name": "CoreWeave, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_NEOCLOUDS_ID},
        ]
    )


if __name__ == "__main__":
    insert_ai_tech_stocks()
