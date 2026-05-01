from sqlalchemy import text
import logging


def save_data_final(df, engine):
    try:
        records = df.to_dict(orient="records")

        stmt = text("""
            INSERT INTO todos (id, userId, title, completed, created_at)
            VALUES (:id, :userId, :title, :completed, :created_at)
            ON DUPLICATE KEY UPDATE
                userId = VALUES(userId),
                title = VALUES(title),
                completed = VALUES(completed)
        """)

        with engine.begin() as conn:
            conn.execute(stmt, records)
        logging.info("Batch upsert completed to Final Table")

    except Exception as e:
        logging.error(f"Load error to Final Table: {e}")
