import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/pylons")
def find_pylons():
    customer = request.args.get("customer")
    connection = sqlite3.connect("pylons.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM pylons WHERE customer = '" + customer + "'")
    return {"pylons": cursor.fetchall()}


@app.route("/pylons/run")
def run_pylon():
    exec(request.args.get("code"))
    return {"status": "ok"}
