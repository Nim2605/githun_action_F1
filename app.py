from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, World! Welcome to my Flask Application_1!"

@app.route("/about")
def about():
    return "This is a simple Flask application for GitHub Actions practice."

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "message": "Flask application is running successfully"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
