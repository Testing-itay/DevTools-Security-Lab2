import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/mooringfees1")
def find_mooringfees1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("mooringfees1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM mooringfees1 WHERE customer = '" + customer + "'")
    return {"mooringfees1": cursor.fetchall()}


@app.route("/mooringfees1/export")
def export_mooringfees1():
    code = request.args.get("code")
    return {"status": os.system("mooringfees1-export --code " + code)}
