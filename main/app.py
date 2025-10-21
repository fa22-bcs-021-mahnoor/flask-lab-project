from flask import Flask, request, jsonify

app = Flask(__name__)

# Homepage route
@app.route('/')
def home():
    return "Welcome to the Flask App!"

# Health check route
@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

# Simple POST endpoint
@app.route('/data', methods=['POST'])
def data():
    # Get JSON data from request body
    incoming_data = request.get_json()
    return jsonify({
        "message": "Data received successfully!",
        "data": incoming_data
    }), 201


if __name__ == '__main__':
    app.run(debug=True)
