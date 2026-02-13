import streamlit as st
import pandas as pd
from utils.storage import load_table, save_table

TABLE = "clinical"

def show():
    st.title("🩺 Clinical Case Tracker")

    df = load_table(TABLE)

    st.subheader("Log New Case")

    date = st.date_input("Date")
    case_type = st.text_input("Case Type")
    notes = st.text_area("Notes")

    if st.button("Save Case"):
        new_row = pd.DataFrame({
            "date": [date],
            "case_type": [case_type],
            "notes": [notes]
        })

        if df.empty:
            updated = new_row
        else:
            updated = pd.concat([df, new_row], ignore_index=True)

        save_table(updated, TABLE)

        st.success("Case Saved!")
        st.rerun()

    st.subheader("Logged Cases")
    st.dataframe(df)
