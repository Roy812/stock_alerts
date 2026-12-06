import os
from pathlib import Path

import psycopg2
# from dotenv import load_dotenv

import constants


# project_root = Path(__file__).resolve().parents[1]
# load_dotenv(project_root / ".env")


def seed_stock_categories() -> None:
    connection_string = os.environ.get("sb_connection_string_shared")
    if not connection_string:
        raise ValueError("sb_connection_string_shared is not configured")

    categories = [
        (constants.STOCK_CATEGORY_HYPERSCALERS_ID, "HYPERSCALERS", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_SEMICONDUCTORS_ID, "SEMICONDUCTORS", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_MEMORY_ID, "MEMORY", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_STORAGE_ID, "STORAGE", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_NEOCLOUDS_ID, "NEOCLOUDS", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_OPTICAL_ID, "OPTICAL", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_POWER_INFRASTRUCTURE_ID, "POWER_INFRASTRUCTURE", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_QUANTUM_COMPUTING_ID, "QUANTUM_COMPUTING", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_CONSUMER_ELECTRONICS_ID, "CONSUMER_ELECTRONICS", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_SOFTWARE_ID, "SOFTWARE", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_CYBERSECURITY_ID, "CYBERSECURITY", constants.SECTOR_AI_TECH_ID),
        (constants.STOCK_CATEGORY_AEROSPACE_DEFENCE_ID, "AEROSPACE_DEFENCE", constants.SECTOR_DEFENCE_TECH_ID),
        (constants.STOCK_CATEGORY_FINTECH_ID, "FINTECH", constants.SECTOR_FINANCIALS_ID),
        (constants.STOCK_CATEGORY_BANKING_ID, "BANKING", constants.SECTOR_FINANCIALS_ID),
        (constants.STOCK_CATEGORY_MRNA_ID, "MRNA", constants.SECTOR_BIOTECH_ID),
        (constants.STOCK_CATEGORY_IMMUNO_ONCOLOGY_ID, "IMMUNO_ONCOLOGY", constants.SECTOR_BIOTECH_ID),
    ]

    connection = psycopg2.connect(connection_string)
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.executemany(
                    """
                    INSERT INTO stock_category (stock_category_id, name, sector_id)
                    OVERRIDING SYSTEM VALUE
                    VALUES (%s, %s, %s)
                    ON CONFLICT (stock_category_id) DO UPDATE
                    SET name = EXCLUDED.name,
                        sector_id = EXCLUDED.sector_id
                    """,
                    categories,
                )
    finally:
        connection.close()


# if __name__ == "__main__":
    # seed_stock_categories()