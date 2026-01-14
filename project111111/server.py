from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # This allows the frontend to access this API

# API Route
@app.route('/api/data', methods=['GET'])
def get_data():
    data = {
        "message": "Hello from Python!",
        "users": ["Alice", "Bob", "Charlie"]
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=8080)