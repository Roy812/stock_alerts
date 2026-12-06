import os
from pathlib import Path

import psycopg2
# from dotenv import load_dotenv

import constants


# project_root = Path(__file__).resolve().parents[1]
# load_dotenv(project_root / ".env")


def seed_sectors() -> None:
    connection_string = os.environ.get("sb_connection_string_shared")
    if not connection_string:
        raise ValueError("sb_connection_string_shared is not configured")

    sectors = [
        (constants.SECTOR_AI_TECH_ID, "AI_TECH"),
        (constants.SECTOR_DEFENCE_TECH_ID, "DEFENCE_TECH"),
        (constants.SECTOR_FINANCIALS_ID, "FINANCIALS"),
        (constants.SECTOR_BIOTECH_ID, "BIOTECH"),
    ]

    connection = psycopg2.connect(connection_string)
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.executemany(
                    """
                    INSERT INTO sector (sector_id, name)
                    OVERRIDING SYSTEM VALUE
                    VALUES (%s, %s)
                    ON CONFLICT (sector_id) DO UPDATE
                    SET name = EXCLUDED.name
                    """,
                    sectors,
                )
                # cursor.execute(
                #     """
                #     SELECT setval(
                #         pg_get_serial_sequence('sector', 'sector_id'),
                #         (SELECT MAX(sector_id) FROM sector)
                #     )
                #     """
                # )
    finally:
        connection.close()


# if __name__ == "__main__":
#     seed_sectors()