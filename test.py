import sqlite3

conn = sqlite3.connect("tracker.db")
cur = conn.cursor()

cur.execute("SELECT * FROM daily_tracker;")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()

