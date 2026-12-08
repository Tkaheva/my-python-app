import os
from datetime import datetime

from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Данные студента: читаем из переменных окружения, с разумным значением по умолчанию.
# На PythonAnywhere задайте их в разделе Web → WSGI-конфиг или Environment variables.
STUDENT_NAME = os.getenv("STUDENT_NAME", "Анастасия Ткаева")
STUDENT_GROUP = os.getenv("STUDENT_GROUP", "ИТ-21")

DEBUG = os.environ.get("FLASK_DEBUG", "false").lower() == "true"


@app.route("/")
def index():
    return render_template(
        "index.html",
        current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        student_name=STUDENT_NAME,
        student_group=STUDENT_GROUP,
    )


@app.route("/info")
def info():
    return jsonify({
        "application": "My Python App",
        "version": "2.0",
        "status": "running",
        "framework": "Flask",
        "deployment": "PythonAnywhere",
        "features": ["Web interface", "JSON API", "Auto-reload"],
    })


@app.route("/features")
def features():
    return render_template("features.html")


@app.route("/health")
def health():
    """Endpoint для проверки живости сервиса (полезно при деплое)."""
    return jsonify({"status": "ok"}), 200


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=DEBUG)
