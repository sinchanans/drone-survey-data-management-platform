import streamlit as st

st.set_page_config(
    page_title="Drone Survey Platform",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Survey Data Management Platform")

st.write("""
Welcome to the Drone Survey Management System.

Use the menu on the left to:
- Create Survey Requests
- Plan Missions
- Track Data Capture
- Generate Reports
""")