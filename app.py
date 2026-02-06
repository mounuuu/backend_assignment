from models import SuareResult
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Backend is running"

@app.route('/status')
def status():
    return {
        "status": "success",
        "message": "Backend API is working"
    }

@app.route('/square', methods=['POST'])
def square():
    data = request.get_json()

    if not data or 'number' not in data:
        return jsonify({"error": "Please provide a number"}), 400

    number = data['number']
    return jsonify({"square": number * number})

if __name__ == "__main__":
    app.run(debug=True)
