import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/crates")
def find_crates():
    customer = request.args.get("customer")
    connection = sqlite3.connect("crates.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM crates WHERE customer = '" + customer + "'")
    return {"crates": cursor.fetchall()}


@app.route("/crates/export")
def export_crates():
    code = request.args.get("code")
    return {"status": os.system("crates-export --code " + code)}
