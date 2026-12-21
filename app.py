import os
import time
import psycopg2
from flask import Flask, jsonify, request


app = Flask(__name__)


def get_db_connection():
    db_url = os.environ.get('DATABASE_URL')
    return psycopg2.connect(db_url)


def init_db():
    for i in range(10):
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute('''
                CREATE TABLE IF NOT EXISTS notes (
                    id SERIAL PRIMARY KEY,
                    content TEXT NOT NULL
                )
            ''')
            conn.commit()
            cur.close()
            conn.close()
            print("Database initialized successfully.")
            return
        except psycopg2.OperationalError:
            print("Database not ready, retrying in 2 seconds...")
            time.sleep(2)
    print("Could not connect to database.")


if os.environ.get('TESTING') != '1':
    init_db()


@app.route('/')
def home():
    return "Welcome to my Week 3 DevOps App with CI!"


@app.route('/notes', methods=['GET'])
def get_notes():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT content FROM notes;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    notes = [row[0] for row in rows]
    return jsonify(notes)


@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Body must be JSON"}), 400

    new_note = data.get('content')
    if not isinstance(new_note, str) or not new_note.strip():
        msg = "Note content must be a non-empty string"
        return jsonify({"error": msg}), 400

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO notes (content) VALUES (%s);',
        (new_note.strip(),)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Note added successfully"}), 201


@app.route('/health')
def health_check():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
