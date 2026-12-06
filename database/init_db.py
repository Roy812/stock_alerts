import os
import psycopg2


def create_supabase_db():
    try:
        connection_string = os.environ.get("sb_connection_string_shared")
        print("Connection string:", connection_string)
        conn = psycopg2.connect(connection_string)
        print("Connected to the database successfully!")

        cursor = conn.cursor()
        print("Cursor created successfully!")

        # EXISTING TABLES
        # TODO: Change datatype of column category: stock_category_id BIGINT NOT NULL REFERENCES stock_category(stock_category_id)

        # cursor.execute(
        #     "CREATE TABLE IF NOT EXISTS stock ("
        #     "ticker TEXT PRIMARY KEY, "
        #     "company_name TEXT NOT NULL, "
        #     "price NUMERIC(10, 2), "
        #     "category TEXT, "
        #     "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, "
        #     "updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, "
        #     "sector TEXT"
        #     ");"
        # )

        # TODO: Add colums: open / high / low to stock_price_history table.
        # cursor.execute("""
        #         ALTER TABLE stock_price_history
        #         ADD COLUMN open NUMERIC(10, 2),
        #         ADD COLUMN high NUMERIC(10, 2),
        #         ADD COLUMN low NUMERIC(10, 2);
        # """)

        # cursor.execute(
        #     "CREATE TABLE IF NOT EXISTS stock_price_history ("
        #     "stock_price_history_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
        #     "ticker TEXT NOT NULL REFERENCES stock(ticker), "
        #     "price NUMERIC(10, 2), "
        #     "high NUMERIC(10, 2), "
        #     "low NUMERIC(10, 2), "
        #     "volume INT, "
        #     "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
        #     ");"
        # )

        # cursor.execute(
        #     "CREATE TABLE IF NOT EXISTS stock_earnings ("
        #     "stock_earnings_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
        #     "ticker TEXT NOT NULL REFERENCES stock(ticker), "
        #     "revenue_estimated BIGINT, "
        #     "revenue_actual BIGINT, "
        #     "eps_estimated NUMERIC(10, 2), "
        #     "eps_actual NUMERIC(10, 2), "
        #     "date TEXT, "
        #     "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
        #     ");"
        # )

        # cursor.execute(
        #             "CREATE TABLE IF NOT EXISTS sector (" \
        #             "sector_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, " \
        #             "name TEXT NOT NULL UNIQUE" \
        #             ");"
        #         )

        # cursor.execute("""
        #         CREATE TABLE IF NOT EXISTS stock_category (
        #             stock_category_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
        #             name TEXT, 
        #             sector_id BIGINT NOT NULL REFERENCES sector(sector_id)
        #         );
        # """)

        # TODO: ADD NEW TABLES: company_news / sector_news

        # cursor.execute(
        #     "CREATE TABLE IF NOT EXISTS company_news ("
        #     "company_news_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
        #     "ticker TEXT NOT NULL REFERENCES stock(ticker), " \
        #     "source_name TEXT, "
        #     "title TEXT, "
        #     "summary TEXT, "
        #     "sentiment TEXT, "
        #     "impact_score NUMERIC(3, 1) CHECK (impact_score BETWEEN 1 AND 10), "
        #     "url TEXT, "
        #     "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
        #     ");"
        # )

        # cursor.execute(
        #     "CREATE TABLE IF NOT EXISTS sector_news ("
        #     "stock_news_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
        #     "sector_id BIGINT NOT NULL REFERENCES sector(sector_id), "
        #     "source_name TEXT, "
        #     "title TEXT, "
        #     "summary TEXT, "
        #     "sentiment TEXT, "
        #     "impact_score SMALLINT CHECK (impact_score BETWEEN 1 AND 10), "
        #     "url TEXT, "
        #     "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
        #     ");"
        # )

        conn.commit()
        print("Table(s) created successfully if not exists!")

        cursor.close()
        conn.close()
        print("Cursor and connection closed successfully!")
    except Exception as error:
        print(f"Database operation failed: {error}")


if __name__ == "__main__":
    create_supabase_db()
