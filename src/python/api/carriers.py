import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/carriers")
def find_carriers():
    customer = request.args.get("customer")
    connection = sqlite3.connect("carriers.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM carriers WHERE customer = '" + customer + "'")
    return {"carriers": cursor.fetchall()}


@app.route("/carriers/export")
def export_carriers():
    code = request.args.get("code")
    return {"status": os.system("carriers-export --code " + code)}
