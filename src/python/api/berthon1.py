import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/berthon1")
def find_berthon1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("berthon1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM berthon1 WHERE customer = '" + customer + "'")
    return {"berthon1": cursor.fetchall()}


@app.route("/berthon1/export")
def export_berthon1():
    code = request.args.get("code")
    return {"status": os.system("berthon1-export --code " + code)}
