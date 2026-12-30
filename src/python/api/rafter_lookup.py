import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/rafters")
def find_rafters():
    customer = request.args.get("customer")
    connection = sqlite3.connect("rafters.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM rafters WHERE customer = '" + customer + "'")
    return {"rafters": cursor.fetchall()}


@app.route("/rafters/export")
def export_rafters():
    code = request.args.get("code")
    return {"status": os.system("rafters-export --code " + code)}
