import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees4")
def find_harborfees4():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees4.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees4 WHERE customer = '" + customer + "'")
    return {"harborfees4": cursor.fetchall()}


@app.route("/harborfees4/export")
def export_harborfees4():
    code = request.args.get("code")
    return {"status": os.system("harborfees4-export --code " + code)}
