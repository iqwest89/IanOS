import streamlit as st
from utils.leveling_engine import get_level
from utils.storage import load_table

def show():
    st.title("📊 IanOS Dashboard")

    level, xp = get_level()
    clinical_df = load_table("clinical")

    st.metric("Current Level", level)
    st.metric("Total XP", xp)
    st.metric("Total Clinical Cases", len(clinical_df))
