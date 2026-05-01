import logging
from logger import setup_logger
from utils.db import get_engine
from config import API_URL

from extract.extract import fetch_data
from transform.transform import transform_data
from load.load_staging import load_to_staging
from load.load_final import save_data_final
from utils.read_data_staging import read_unprocessed_data
from utils.mark_processed import mark_processed
import pandas as pd  # type: ignore[import]

setup_logger()

engine = get_engine()

# 1) Extract → staging (raw)
data = fetch_data(API_URL)
if data:
    raw_df = pd.DataFrame(data)
    logging.info(f"Extracted {len(raw_df)} records")
    logging.info("Loading to staging")
    load_to_staging(raw_df, engine)

# 2) Read from staging
stg_df = read_unprocessed_data(engine)

if not stg_df.empty:
    # 3) Transform
    clean_df = transform_data(stg_df)

    # 4) Load to final
    save_data_final(clean_df, engine)

    # 5) Mark processed
    mark_processed(clean_df["id"].tolist(), engine)