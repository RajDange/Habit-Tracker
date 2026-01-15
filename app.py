from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import date

app = Flask(__name__)
DB_NAME = "tracker.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    today = date.today().isoformat()

    conn = get_db_connection()
    habit = conn.execute(
        "SELECT * FROM daily_tracker WHERE activity_date = ?",
        (today,)
    ).fetchone()
    conn.close()

    return render_template("index.html", habit=habit, today=today)


@app.route("/add", methods=["POST"])
def add_habit():
    today = date.today().isoformat()

    data = (
        today,
        int(request.form.get("wake_up", 0)),
        int(request.form.get("gym", 0)),
        int(request.form.get("protein", 0)),
        int(request.form.get("fruit", 0)),
        int(request.form.get("water", 0)),
        int(request.form.get("bgmi", 0)),
        int(request.form.get("leetcode", 0)),
        int(request.form.get("azure", 0)),
        int(request.form.get("revision", 0)),
        int(request.form.get("journal", 0)),
        int(request.form.get("sleep", 0)),
    )

    conn = get_db_connection()
    conn.execute("""
            INSERT INTO daily_tracker (
                activity_date, wake_up, gym, protein, fruit, water,
                bgmi, leetcode, azure, revision, journal, sleep
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
         
        """, data)

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
