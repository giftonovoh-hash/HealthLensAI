import sqlite3

connection = sqlite3.connect("healthlens.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    bmi REAL,
    bmi_status TEXT,
    risk_level TEXT,
    health_score INTEGER
)
""")

connection.commit()
connection.close()

print("Database created successfully!")