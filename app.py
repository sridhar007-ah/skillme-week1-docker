import os
import time
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_db_connection():
    # Read the database URL from environment variables
    db_url = os.environ.get('DATABASE_URL')
    return psycopg2.connect(db_url)

def init_db():
    # Keep trying to connect for 10 seconds in case the DB is still starting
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
            print("Database not ready yet, retrying in 2 seconds...")
            time.sleep(2)
    print("Could not connect to database.")

# Call the init function when the app starts
init_db()

@app.route('/')
def home():
    return "Welcome to my Week 2 DevOps App with PostgreSQL!"

@app.route('/notes', methods=['GET'])
def get_notes():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT content FROM notes;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    # Convert the list of tuples into a simple list of strings
    notes = [row[0] for row in rows]
    return jsonify(notes)

@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json()
    new_note = data.get('content')
    
    if not new_note:
        return jsonify({"error": "Missing 'content' in request body"}), 400
        
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO notes (content) VALUES (%s);', (new_note,))
    conn.commit()
    cur.close()
    conn.close()
    
    return jsonify({"message": "Note added successfully"}), 201

@app.route('/health')
def health_check():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)