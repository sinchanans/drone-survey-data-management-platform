import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.title("📊 Survey Reports & Analytics")

conn = sqlite3.connect("survey.db")

missions = pd.read_sql(
    "SELECT * FROM missions",
    conn
)

survey_data = pd.read_sql(
    "SELECT * FROM survey_data",
    conn
)

conn.close()

# KPI Metrics
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_area = survey_data["area_surveyed"].sum() if len(survey_data) > 0 else 0

avg_flight_time = (
    round(survey_data["flight_time"].mean(), 2)
    if len(survey_data) > 0 else 0
)

completion_rate = (
    round(
        (len(missions[missions["mission_status"]=="Completed"])
        / len(missions))*100,2
    )
    if len(missions) > 0 else 0
)

total_images = (
    survey_data["images_captured"].sum()
    if len(survey_data) > 0 else 0
)

col1.metric("Total Area Surveyed", total_area)
col2.metric("Avg Flight Time", avg_flight_time)
col3.metric("Completion Rate %", completion_rate)
col4.metric("Images Captured", total_images)

st.divider()

# Mission Status Chart
if len(missions) > 0:

    status_count = (
        missions["mission_status"]
        .value_counts()
        .reset_index()
    )

    status_count.columns = [
        "Status",
        "Count"
    ]

    fig = px.pie(
        status_count,
        names="Status",
        values="Count",
        title="Mission Status Distribution"
    )

    st.plotly_chart(fig)

# Data Table
st.subheader("Survey Data")

st.dataframe(survey_data)