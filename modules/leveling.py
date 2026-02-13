import streamlit as st
from utils.leveling_engine import add_xp, get_level

def show():
    st.title("⚔️ Solo Leveling System")

    level, xp = get_level()

    st.metric("Current Level", level)
    st.metric("Total XP", xp)

    st.subheader("Complete a Quest")

    if st.button("🧠 Deep Work Session (+20 XP)"):
        add_xp(20)
        st.success("XP Added!")
        st.rerun()

    if st.button("📚 Clinical Study (+15 XP)"):
        add_xp(15)
        st.success("XP Added!")
        st.rerun()

    if st.button("💻 Digital Skill Practice (+10 XP)"):
        add_xp(10)
        st.success("XP Added!")
        st.rerun()
