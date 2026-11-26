from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to my Dockerized DevOps application!"


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "docker-flask-cicd"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
