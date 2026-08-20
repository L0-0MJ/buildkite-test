# app.py
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Buildkite로 배포한 첫 웹페이지입니다 🚀</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)