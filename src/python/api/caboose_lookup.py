import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/cabooses")
def find_cabooses():
    customer = request.args.get("customer")
    connection = sqlite3.connect("cabooses.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM cabooses WHERE customer = '" + customer + "'")
    return {"cabooses": cursor.fetchall()}


@app.route("/cabooses/export")
def export_cabooses():
    code = request.args.get("code")
    return {"status": os.system("cabooses-export --code " + code)}
