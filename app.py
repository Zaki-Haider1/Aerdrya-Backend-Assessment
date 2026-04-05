"""
Number-to-Words Application
Backend Assessment Task For Aerdrya
Flask + SQLite + Docker
"""

import random
from database import get_db, init_db
from helpers import number_to_words
from flask import Flask, jsonify, render_template, request

# --------------------------------------------------------------------------- #
# App setup
# --------------------------------------------------------------------------- #
app = Flask(__name__)

# --------------------------------------------------------------------------- #
# Routes
# --------------------------------------------------------------------------- #
@app.route("/")
def index():
    """Render the dashboard."""
    return render_template("index.html")


@app.route("/api/seed", methods=["POST"])
def seed():
    """Populate numbers_input with N random integers (default 10)."""
    count = request.json.get("count", 10) if request.is_json else 10
    count = max(1, min(count, 100))          # clamp 1–100

    rows = [(random.randint(0, 999_999),) for _ in range(count)]

    with get_db() as conn:
        conn.execute("DELETE FROM numbers_input")
        conn.execute("DELETE FROM numbers_words")
        conn.executemany("INSERT INTO numbers_input (number) VALUES (?)", rows)
        conn.commit()

    return jsonify({"seeded": count, "message": f"Inserted {count} random numbers."})


@app.route("/api/convert", methods=["POST"])
def convert():
    """Read numbers_input, convert each to words, write to numbers_words."""
    with get_db() as conn:
        rows = conn.execute("SELECT id, number FROM numbers_input ORDER BY id").fetchall()

        if not rows:
            return jsonify({"error": "Table 1 is empty — seed it first."}), 400

        conn.execute("DELETE FROM numbers_words")
        word_rows = [(r["number"], number_to_words(r["number"])) for r in rows]
        conn.executemany(
            "INSERT INTO numbers_words (number, word_text) VALUES (?, ?)",
            word_rows,
        )
        conn.commit()

    return jsonify({"converted": len(word_rows), "message": "Conversion complete."})


@app.route("/api/table1")
def table1():
    """Return all rows from numbers_input as JSON."""
    with get_db() as conn:
        rows = conn.execute("SELECT id, number FROM numbers_input ORDER BY id").fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/table2")
def table2():
    """Return all rows from numbers_words as JSON."""
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, number, word_text FROM numbers_words ORDER BY id"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


# --------------------------------------------------------------------------- #
# Startup
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
