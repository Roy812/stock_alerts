

# REMOVES ALL ROWS WITH DOUBLE DATES IN stock_price_history
        
        # cursor.execute(
        #     """
        #     WITH ranked AS (
        #         SELECT
        #             stock_price_history_id,
        #             ROW_NUMBER() OVER (
        #                 PARTITION BY ticker, created_at::date
        #                 ORDER BY stock_price_history_id ASC
        #             ) AS row_num,
        #             COUNT(*) OVER (
        #                 PARTITION BY ticker, created_at::date
        #             ) AS date_count
        #         FROM stock_price_history
        #     )
        #     DELETE FROM stock_price_history AS history
        #     USING ranked
        #     WHERE history.stock_price_history_id = ranked.stock_price_history_id
        #       AND ranked.row_num > 1
        #       AND ranked.date_count > 1
        #     RETURNING
        #         history.stock_price_history_id,
        #         history.ticker,
        #         history.created_at;
        #     """
        # )
        # deleted_rows = cursor.fetchall()
        # print("Deleted rows:", deleted_rows)