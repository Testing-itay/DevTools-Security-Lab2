import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/mooringfees2")
def find_mooringfees2():
    customer = request.args.get("customer")
    connection = sqlite3.connect("mooringfees2.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM mooringfees2 WHERE customer = '" + customer + "'")
    return {"mooringfees2": cursor.fetchall()}


@app.route("/mooringfees2/export")
def export_mooringfees2():
    code = request.args.get("code")
    return {"status": os.system("mooringfees2-export --code " + code)}
