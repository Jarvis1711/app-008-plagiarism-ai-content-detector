from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify(
        app_name="Plagiarism & AI-Content Detector",
        app_number=8,
        summary="Scans text to determine the likelihood of being GPT-generated.",
        status="running"
    )


@app.post("/poc")
def poc():
    payload = request.get_json(silent=True) or {}
    return jsonify(
        message="Proof-of-concept endpoint reached",
        app_name="Plagiarism & AI-Content Detector",
        received=payload
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
