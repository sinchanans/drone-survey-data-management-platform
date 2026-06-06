import streamlit as st
import sqlite3
import pandas as pd

st.title("📸 Data Capture")

conn = sqlite3.connect("survey.db")

missions = pd.read_sql(
    "SELECT mission_id FROM missions",
    conn
)

if len(missions) == 0:
    st.warning("No missions found.")
else:

    mission_id = st.selectbox(
        "Mission ID",
        missions["mission_id"]
    )

    images_captured = st.number_input(
        "Images Captured",
        min_value=0
    )

    area_surveyed = st.number_input(
        "Area Surveyed (Acres)",
        min_value=0.0
    )

    flight_time = st.number_input(
        "Flight Time (Minutes)",
        min_value=0
    )

    mission_status = st.selectbox(
        "Mission Status",
        ["Assigned", "In Progress", "Completed"]
    )

    if st.button("Save Data"):

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO survey_data(
            mission_id,
            images_captured,
            area_surveyed,
            flight_time,
            mission_status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            mission_id,
            images_captured,
            area_surveyed,
            flight_time,
            mission_status
        ))

        conn.commit()

        # Update mission status
        cursor.execute("""
        UPDATE missions
        SET mission_status=?
        WHERE mission_id=?
        """,
        (
            mission_status,
            mission_id
        ))

        conn.commit()

        st.success("Data Saved Successfully!")

conn.close()