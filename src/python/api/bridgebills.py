import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/bridgebills")
def find_bridgebills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("bridgebills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM bridgebills WHERE customer = '" + customer + "'")
    return {"bridgebills": cursor.fetchall()}


@app.route("/bridgebills/export")
def export_bridgebills():
    code = request.args.get("code")
    return {"status": os.system("bridgebills-export --code " + code)}
