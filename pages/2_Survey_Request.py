import streamlit as st
import sqlite3

st.title("📋 Create Survey Request")

project_name = st.text_input("Project Name")
client_name = st.text_input("Client Name")
location = st.text_input("Location")

priority = st.selectbox(
    "Priority",
    ["Low", "Medium", "High"]
)

if st.button("Create Survey"):

    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO surveys
        (project_name, client_name, location, priority, status)
        VALUES (?, ?, ?, ?, ?)
    """,
    (
        project_name,
        client_name,
        location,
        priority,
        "Planned"
    ))

    conn.commit()
    conn.close()

    st.success("Survey Created Successfully!")