import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees7")
def find_harborfees7():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees7.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees7 WHERE customer = '" + customer + "'")
    return {"harborfees7": cursor.fetchall()}


@app.route("/harborfees7/export")
def export_harborfees7():
    code = request.args.get("code")
    return {"status": os.system("harborfees7-export --code " + code)}
