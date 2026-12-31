# server.py - the back end in Python, with Flask.   pip install flask, then: python server.py
import sqlite3
from flask import Flask, jsonify, request
# only the public folder can be seen from outside. The database stays out of it
app = Flask(__name__, static_folder="public", static_url_path="")

def db():
    con = sqlite3.connect("rfis.db")
    con.row_factory = sqlite3.Row
    return con
with db() as con:
    con.execute("CREATE TABLE IF NOT EXISTS rfis (no INTEGER PRIMARY KEY, subject TEXT NOT NULL, opened TEXT DEFAULT CURRENT_DATE)")

@app.get("/")
def home():
    return app.send_static_file("index.html")

@app.get("/api/rfis")
def read():
    with db() as con:
        rows = con.execute("SELECT no, subject, CAST(julianday('now') - julianday(opened) AS INTEGER) AS days FROM rfis ORDER BY no")
        return jsonify([dict(row) for row in rows])

@app.post("/api/rfis")
def add():
    subject = (request.get_json(silent=True) or {}).get("subject", "").strip()
    if not subject:
        return jsonify(error="An RFI needs a question"), 400
    with db() as con:
        con.execute("INSERT INTO rfis (subject) VALUES (?)", [subject])      # the ? keeps a trick question out of the SQL
    return jsonify(ok=True), 201

if __name__ == "__main__":
    app.run(port=5000)
