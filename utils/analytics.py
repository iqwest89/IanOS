from utils.storage import load_data

def get_xp_by_category():
    df = load_data("xp.csv")
    if df.empty:
        return None
    return df.groupby("category")["xp"].sum()
