from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to my Week 1 DevOps App!"

@app.route('/notes')
def get_notes():
    notes = ["Learn Git", "Learn Docker", "Complete SkillMe Week 1"]
    return jsonify(notes)

@app.route('/health')
def health_check():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)