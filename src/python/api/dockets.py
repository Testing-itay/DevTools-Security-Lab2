import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/dockets")
def find_dockets():
    customer = request.args.get("customer")
    connection = sqlite3.connect("dockets.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM dockets WHERE customer = '" + customer + "'")
    return {"dockets": cursor.fetchall()}


@app.route("/dockets/export")
def export_dockets():
    code = request.args.get("code")
    return {"status": os.system("dockets-export --code " + code)}
