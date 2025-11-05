import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_MESSAGE = os.getenv('APP_MESSAGE', 'Hello from default APP_MESSAGE')
APP_HEALTH = os.getenv('APP_HEALTH', 'OK')

@app.route('/')
def index():
    return f"{APP_MESSAGE}\n"

@app.route('/health')
def health():
    return jsonify(status=APP_HEALTH)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
