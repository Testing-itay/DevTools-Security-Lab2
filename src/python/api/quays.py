import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/quays")
def find_quays():
    customer = request.args.get("customer")
    connection = sqlite3.connect("quays.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM quays WHERE customer = '" + customer + "'")
    return {"quays": cursor.fetchall()}


@app.route("/quays/export")
def export_quays():
    code = request.args.get("code")
    return {"status": os.system("quays-export --code " + code)}
