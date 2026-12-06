import constants

from repository.stock_repository import add_stocks


def seed_ai_tech_stocks() -> None:
    add_stocks(
        [
            {"ticker": "META", "company_name": "Meta Platforms, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "GOOGL", "company_name": "Alphabet Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "AMZN", "company_name": "Amazon.com, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},
            {"ticker": "MSFT", "company_name": "Microsoft Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_HYPERSCALERS_ID},

            {"ticker": "AMD", "company_name": "Advanced Micro Devices, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},
            {"ticker": "NVDA", "company_name": "NVIDIA Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},
            {"ticker": "AVGO", "company_name": "Broadcom Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},
            {"ticker": "MRVL", "company_name": "Marvell Technology, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SEMICONDUCTORS_ID},

            {"ticker": "MU", "company_name": "Micron Technology", "price": 0.00, "category": constants.STOCK_CATEGORY_MEMORY_ID},
            {"ticker": "SNDK", "company_name": "Sandisk Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_MEMORY_ID},
            {"ticker": "SKHY", "company_name": "SK hynix Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_MEMORY_ID},

            {"ticker": "STX", "company_name": "Seagate Technology Holdings", "price": 0.00, "category": constants.STOCK_CATEGORY_STORAGE_ID},
            {"ticker": "WDC", "company_name": "Western Digital Corporation", "price": 0.00, "category": constants.STOCK_CATEGORY_STORAGE_ID},

            {"ticker": "NBIS", "company_name": "Nebius Group N.V.", "price": 0.00, "category": constants.STOCK_CATEGORY_NEOCLOUDS_ID},
            {"ticker": "CRWV", "company_name": "CoreWeave, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_NEOCLOUDS_ID},

            {"ticker": "IONQ", "company_name": "IonQ, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_QUANTUM_COMPUTING_ID},
            {"ticker": "RGTI", "company_name": "Rigetti Computing, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_QUANTUM_COMPUTING_ID},
            {"ticker": "QBTS", "company_name": "D-Wave Quantum Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_QUANTUM_COMPUTING_ID},
            {"ticker": "QUBT", "company_name": "Quantum Computing Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_QUANTUM_COMPUTING_ID},

            {"ticker": "AAPL", "company_name": "Apple Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_CONSUMER_ELECTRONICS_ID},
            
            {"ticker": "PLTR", "company_name": "Palantir Technologies Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SOFTWARE_ID},
            {"ticker": "SNOW", "company_name": "Snowflake Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_SOFTWARE_ID},

            {"ticker": "CRWD", "company_name": "CrowdStrike Holdings, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_CYBERSECURITY_ID},
            {"ticker": "NET", "company_name": "Cloudflare, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_CYBERSECURITY_ID},
        ]
    )


def seed_defence_tech_stocks() -> None:
    add_stocks(
        [
            {"ticker": "KTOS", "company_name": "Kratos Defense & Security Solutions, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_AEROSPACE_DEFENCE_ID},
        ]
    )


def seed_financials_stocks() -> None:
    add_stocks(
        [
            {"ticker": "SOFI", "company_name": "SoFi Technologies, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_FINTECH_ID},
            {"ticker": "NU", "company_name": "Nu Holdings Ltd.", "price": 0.00, "category": constants.STOCK_CATEGORY_FINTECH_ID},
        ]
    )


def seed_biotech_stocks() -> None:
    add_stocks(
        [
            {"ticker": "MRNA", "company_name": "Moderna, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_MRNA_ID},
            {"ticker": "IOVA", "company_name": "Iovance Biotherapeutics, Inc.", "price": 0.00, "category": constants.STOCK_CATEGORY_IMMUNO_ONCOLOGY_ID},
        ]
    )


if __name__ == "__main__":
    seed_ai_tech_stocks()
    seed_defence_tech_stocks()
    seed_financials_stocks()
    seed_biotech_stocks()
