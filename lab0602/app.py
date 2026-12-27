# Приложение ЛР6: вариант A
"""Небольшое Flask-приложение для лабораторных по CI/CD."""
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "Hello, CI/CD!", "version": "1.0.0"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
