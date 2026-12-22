import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees10")
def find_harborfees10():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees10.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees10 WHERE customer = '" + customer + "'")
    return {"harborfees10": cursor.fetchall()}


@app.route("/harborfees10/export")
def export_harborfees10():
    code = request.args.get("code")
    return {"status": os.system("harborfees10-export --code " + code)}
