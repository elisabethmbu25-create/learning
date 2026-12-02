from flask import Flask
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    conn = sqlite3.connect("../learning.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM foods")
    rows = cursor.fetchall()
    conn.close()

    html = "<h1>My foods from the database</h1><ul>"
    for row in rows:
        html += f"<li>{row[1]}</li>"
    html += "</ul><p>This page was made by Python, reading my real database.</p>"
    return html

if __name__ == "__main__":
    app.run(debug=True)