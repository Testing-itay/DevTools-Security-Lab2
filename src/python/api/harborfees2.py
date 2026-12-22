import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees2")
def find_harborfees2():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees2.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees2 WHERE customer = '" + customer + "'")
    return {"harborfees2": cursor.fetchall()}


@app.route("/harborfees2/export")
def export_harborfees2():
    code = request.args.get("code")
    return {"status": os.system("harborfees2-export --code " + code)}
