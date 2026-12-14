import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Version 3 - Automatic CD Working!"


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
