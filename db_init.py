import sqlite3

conn = sqlite3.connect("tracker.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS daily_tracker (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity_date DATE UNIQUE,

    wake_up INTEGER,
    gym INTEGER,
    protein INTEGER,
    fruit INTEGER,
    water INTEGER,
    bgmi INTEGER,
    leetcode INTEGER,
    azure INTEGER,
    revision INTEGER,
    journal INTEGER,
    sleep INTEGER,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")

conn.commit()
conn.close()

print("✅ Database and table created successfully")
