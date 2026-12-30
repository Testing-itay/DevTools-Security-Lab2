import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/bollards")
def find_bollards():
    customer = request.args.get("customer")
    connection = sqlite3.connect("bollards.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM bollards WHERE customer = '" + customer + "'")
    return {"bollards": cursor.fetchall()}


@app.route("/bollards/export")
def export_bollards():
    code = request.args.get("code")
    return {"status": os.system("bollards-export --code " + code)}
