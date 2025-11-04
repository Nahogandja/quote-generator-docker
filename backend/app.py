from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

quotes = [
    "Believe in yourself!",
    "In life you must kukut",
    "Keep pushing forward.",
    "Every day is a second chance.",
    "Dream big, work hard.",
    "Stay positive, work hard, make it happen.",
    "The world is cold place, be just as cold."
]

@app.route('/quote', methods=['GET'])
def get_quote():
    return jsonify({"quote": random.choice(quotes)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
