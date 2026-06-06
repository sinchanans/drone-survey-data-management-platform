import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
st.title("🚁 Drone Survey Dashboard")

conn = sqlite3.connect("survey.db")

surveys = pd.read_sql("SELECT * FROM surveys", conn)
missions = pd.read_sql("SELECT * FROM missions", conn)
data = pd.read_sql("SELECT * FROM survey_data", conn)

conn.close()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Surveys", len(surveys))
col2.metric("Total Missions", len(missions))

completed = len(
    missions[
        missions["mission_status"] == "Completed"
    ]
)

col3.metric("Completed Missions", completed)

col4.metric(
    "Images Captured",
    data["images_captured"].sum()
    if len(data) > 0 else 0
)
if len(missions) > 0:

    fig = px.bar(
        missions,
        x="mission_id",
        color="mission_status",
        title="Mission Status Overview"
    )

    st.plotly_chart(fig)
st.subheader("Mission Data")
st.dataframe(data)