import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees15")
def find_harborfees15():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees15.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees15 WHERE customer = '" + customer + "'")
    return {"harborfees15": cursor.fetchall()}


@app.route("/harborfees15/export")
def export_harborfees15():
    code = request.args.get("code")
    return {"status": os.system("harborfees15-export --code " + code)}
