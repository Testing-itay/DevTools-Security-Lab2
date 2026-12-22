import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/wharves")
def find_wharves():
    customer = request.args.get("customer")
    connection = sqlite3.connect("wharves.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM wharves WHERE customer = '" + customer + "'")
    return {"wharves": cursor.fetchall()}


@app.route("/wharves/export")
def export_wharves():
    code = request.args.get("code")
    return {"status": os.system("wharves-export --code " + code)}
