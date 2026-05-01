from sqlalchemy import text

def mark_processed(ids, engine):
    stmt = text("""
        UPDATE todos_staging
        SET processed = 1
        WHERE id IN :ids
    """)
    with engine.begin() as conn:
        conn.execute(stmt, {"ids": tuple(ids)})