from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("sqlite:///database.db")

def load_table(table_name):
    try:
        return pd.read_sql_table(table_name, engine)
    except:
        return pd.DataFrame()

def save_table(df, table_name):
    df.to_sql(table_name, engine, if_exists="replace", index=False)
