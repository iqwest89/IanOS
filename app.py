import streamlit as st
from modules import overview, clinical, billing, digital, finance, reflection, leveling

st.set_page_config(page_title="IanOS", layout="wide")

st.sidebar.title("🧠 IanOS Navigation")

page = st.sidebar.selectbox(
    "Go to",
    [
        "Overview",
        "Clinical",
        "Billing",
        "Digital",
        "Finance",
        "Reflection",
        "Solo Leveling"
    ]
)

if page == "Overview":
    overview.show()

elif page == "Clinical":
    clinical.show()

elif page == "Billing":
    billing.show()

elif page == "Digital":
    digital.show()

elif page == "Finance":
    finance.show()

elif page == "Reflection":
    reflection.show()

elif page == "Solo Leveling":
    leveling.show()
