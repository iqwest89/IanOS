import pandas as pd
from utils.storage import load_table, save_table

TABLE = "xp"

def add_xp(amount):
    df = load_table(TABLE)

    if df.empty:
        total = amount
    else:
        total = df["total_xp"].iloc[0] + amount

    new_df = pd.DataFrame({"total_xp": [total]})
    save_table(new_df, TABLE)

def get_level():
    df = load_table(TABLE)

    if df.empty:
        return 1, 0

    total_xp = df["total_xp"].iloc[0]
    level = total_xp // 100
    return level, total_xp
