import os
import sys

from flask import Flask, jsonify

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "libs", "shared"))
from utils import greet  # noqa: E402  (функция из submodule)

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": greet("Container Registry"), "version": os.environ.get("APP_VERSION", "1.0.0")})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
