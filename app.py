from flask import Flask, render_template, request, redirect
from db import get_connection
from datetime import date

app = Flask(__name__)



@app.route("/")

def index():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*) 
        FROM daily_tracker 
        WHERE activity_date = CURRENT_DATE
    """)
    today_count = cur.fetchone()[0]

    return render_template(
        "index.html",
        today=date.today(),
        today_count=today_count
    )

def home():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT activity_date,
               COUNT(*) AS entries
        FROM daily_tracker
        GROUP BY activity_date
        ORDER BY activity_date DESC
    """)
    data = cur.fetchall()

    conn.close()
    return render_template("index.html", data=data)

def yn(field):
    return "Yes" if request.form.get(field) == "1" else ""

@app.route("/add", methods=["POST"])
def add_habit():
    conn = get_connection()
    cur = conn.cursor()

    sql = """
    INSERT INTO daily_tracker (
        activity_date, wake_up, gym, protein, fruit,
        water, bgmi, leetcode, azure, revision, journal, sleep
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        date.today(),
        yn("wake_up"),
        yn("gym"),
        yn("protein"),
        yn("fruit"),
        yn("water"),
        yn("bgmi"),
        yn("leetcode"),
        yn("azure"),
        yn("revision"),
        yn("journal"),
        yn("sleep"),
    )

    cur.execute(sql, values)
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/history")
def history():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT * FROM daily_tracker
        ORDER BY activity_date DESC, created_at DESC
    """)

    data = cur.fetchall()
    return render_template("history.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)


import webbrowser
import threading

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

if __name__ == "__main__":
    # Start a thread to open browser
    threading.Timer(1.0, open_browser).start()
    app.run(debug=False)  # set debug=False for exe