import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/barrels")
def find_barrels():
    customer = request.args.get("customer")
    connection = sqlite3.connect("barrels.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM barrels WHERE customer = '" + customer + "'")
    return {"barrels": cursor.fetchall()}


@app.route("/barrels/export")
def export_barrels():
    code = request.args.get("code")
    return {"status": os.system("barrels-export --code " + code)}
