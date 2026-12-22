"""Verity: a small Flask assignment similarity checker (local classroom demo)."""
from collections import Counter
from math import sqrt
import re
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())

def similarity(left, right):
    """Cosine similarity over term-frequency vectors, returned as 0..100."""
    a, b = Counter(words(left)), Counter(words(right))
    if not a or not b:
        return 0
    dot = sum(value * b.get(term, 0) for term, value in a.items())
    norm_a = sqrt(sum(value * value for value in a.values()))
    norm_b = sqrt(sum(value * value for value in b.values()))
    return round(100 * dot / (norm_a * norm_b))

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/scan")
def scan():
    data = request.get_json(silent=True) or {}
    submissions = data.get("submissions", [])
    try:
        threshold = int(data.get("threshold", 25))
    except (TypeError, ValueError):
        threshold = 25
    if not isinstance(submissions, list) or len(submissions) < 2:
        return jsonify(error="Upload at least two text submissions."), 400
    if len(submissions) > 100:
        return jsonify(error="A maximum of 100 submissions can be scanned at once."), 400
    cleaned = []
    for item in submissions:
        if not isinstance(item, dict) or not isinstance(item.get("text"), str):
            return jsonify(error="Each submission must contain a filename and text."), 400
        cleaned.append({"name": item.get("name", "submission.txt")[:180], "text": item["text"][:1_000_000]})
    pairs = []
    for i, left in enumerate(cleaned):
        for right in cleaned[i + 1:]:
            score = similarity(left["text"], right["text"])
            pairs.append({"a": left["name"], "b": right["name"], "pct": score})
    pairs.sort(key=lambda pair: pair["pct"], reverse=True)
    return jsonify(submissions=len(cleaned), threshold=max(0, min(100, threshold)), results=pairs)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
