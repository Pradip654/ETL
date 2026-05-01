# utils/read_staging.py
import pandas as pd

def read_unprocessed_data(engine):
    return pd.read_sql(
        "SELECT * FROM todos_staging WHERE processed = 0",
        con=engine
    )