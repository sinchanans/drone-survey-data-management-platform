import sqlite3

# Create database connection
conn = sqlite3.connect("survey.db")

cursor = conn.cursor()

# Survey table
cursor.execute("""
CREATE TABLE IF NOT EXISTS surveys(
    survey_id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT,
    client_name TEXT,
    location TEXT,
    priority TEXT,
    status TEXT
)
""")

# Mission table
cursor.execute("""
CREATE TABLE IF NOT EXISTS missions(
    mission_id INTEGER PRIMARY KEY AUTOINCREMENT,
    survey_id INTEGER,
    pilot_name TEXT,
    drone_id TEXT,
    flight_date TEXT,
    mission_status TEXT
)
""")

# Processing table
cursor.execute("""
CREATE TABLE IF NOT EXISTS processing(
    process_id INTEGER PRIMARY KEY AUTOINCREMENT,
    survey_id INTEGER,
    processing_status TEXT,
    report_status TEXT
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS survey_data(
    data_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_id INTEGER,
    images_captured INTEGER,
    area_surveyed REAL,
    flight_time INTEGER,
    mission_status TEXT
)
""")

conn.commit()
conn.close()

print("Database and tables created successfully!")