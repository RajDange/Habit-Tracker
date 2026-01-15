import sqlite3

conn = sqlite3.connect("tracker.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE daily_tracker (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    activity_date DATE NOT NULL,

    wake_up TEXT,
    gym TEXT,
    protein TEXT,
    fruit TEXT,
    water TEXT,
    bgmi TEXT,
    leetcode TEXT,
    azure TEXT,
    revision TEXT,
    journal TEXT,
    sleep TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")

conn.commit()
conn.close()

print("✅ Fresh database created successfully")
