import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/trelliss")
def find_trelliss():
    customer = request.args.get("customer")
    connection = sqlite3.connect("trelliss.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM trelliss WHERE customer = '" + customer + "'")
    return {"trelliss": cursor.fetchall()}


@app.route("/trelliss/export")
def export_trelliss():
    code = request.args.get("code")
    return {"status": os.system("trelliss-export --code " + code)}
