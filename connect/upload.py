import os
from pathlib import Path
import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas

conn = snowflake.connector.connect(
    account="FFTZNPL-IP42115",
    user="mohamedelkhamaty4@gmail.com",
    private_key_file=r"connect/rsa_key.p8",
    warehouse="MY_WH",
    database="VESSEL_DETENTION",
    schema="stage",
)

for f in Path(r"datasets/23_26").glob("*.csv"):
    df = pd.read_csv(f)
    table = f.stem.upper().replace(" ", "_").replace("-", "_")
    write_pandas(conn, df, table, auto_create_table=True, overwrite=True)
    print(f"{table}: {len(df)} row")

conn.close()