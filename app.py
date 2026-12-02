
from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def create_database():
    conn = sqlite3.connect("notes.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_note", methods=["POST"])
def add_note():
    content = request.json.get("content")

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = sqlite3.connect("notes.db")
    conn.execute("INSERT INTO notes (content) VALUES (?)", (content,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"})

@app.route("/get_notes")
def get_notes():
    conn = sqlite3.connect("notes.db")
    notes = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    conn.close()

    return jsonify([{"id": n[0], "content": n[1]} for n in notes])

if __name__ == "__main__":
    create_database()
    app.run(debug=True)
