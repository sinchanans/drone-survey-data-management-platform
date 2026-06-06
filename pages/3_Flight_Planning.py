import streamlit as st
import sqlite3
import pandas as pd

st.title("✈️ Flight Planning")

conn = sqlite3.connect("survey.db")

# Load surveys
surveys = pd.read_sql(
    "SELECT survey_id, project_name FROM surveys",
    conn
)

if len(surveys) == 0:
    st.warning("No surveys available. Create a survey first.")
else:

    survey_id = st.selectbox(
        "Select Survey",
        surveys["survey_id"]
    )

    pilot_name = st.text_input("Pilot Name")

    drone_id = st.text_input("Drone ID")

    flight_date = st.date_input("Flight Date")

    if st.button("Assign Mission"):

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO missions
        (
            survey_id,
            pilot_name,
            drone_id,
            flight_date,
            mission_status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            survey_id,
            pilot_name,
            drone_id,
            str(flight_date),
            "Assigned"
        ))

        conn.commit()

        st.success("Mission Assigned Successfully!")

conn.close()