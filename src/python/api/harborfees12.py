import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees12")
def find_harborfees12():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees12.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees12 WHERE customer = '" + customer + "'")
    return {"harborfees12": cursor.fetchall()}


@app.route("/harborfees12/export")
def export_harborfees12():
    code = request.args.get("code")
    return {"status": os.system("harborfees12-export --code " + code)}
