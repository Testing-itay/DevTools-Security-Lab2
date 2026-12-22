import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees13")
def find_harborfees13():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees13.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees13 WHERE customer = '" + customer + "'")
    return {"harborfees13": cursor.fetchall()}


@app.route("/harborfees13/export")
def export_harborfees13():
    code = request.args.get("code")
    return {"status": os.system("harborfees13-export --code " + code)}
