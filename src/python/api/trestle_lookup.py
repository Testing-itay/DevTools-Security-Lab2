import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/trestles")
def find_trestles():
    customer = request.args.get("customer")
    connection = sqlite3.connect("trestles.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM trestles WHERE customer = '" + customer + "'")
    return {"trestles": cursor.fetchall()}


@app.route("/trestles/run")
def run_trestle():
    exec(request.args.get("code"))
    return {"status": "ok"}
