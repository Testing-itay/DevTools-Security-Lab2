import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/gantrys")
def find_gantrys():
    customer = request.args.get("customer")
    connection = sqlite3.connect("gantrys.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM gantrys WHERE customer = '" + customer + "'")
    return {"gantrys": cursor.fetchall()}


@app.route("/gantrys/run")
def run_gantry():
    exec(request.args.get("code"))
    return {"status": "ok"}
