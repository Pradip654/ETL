import logging

def load_to_staging(df, engine):
    try:
        df.to_sql(
            "todos_staging",
            con=engine,
            if_exists="append",
            index=False
        )
        logging.info("Loaded to staging")
    except Exception:
        logging.exception("Staging load failed")