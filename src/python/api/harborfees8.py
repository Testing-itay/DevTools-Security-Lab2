import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees8")
def find_harborfees8():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees8.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees8 WHERE customer = '" + customer + "'")
    return {"harborfees8": cursor.fetchall()}


@app.route("/harborfees8/export")
def export_harborfees8():
    code = request.args.get("code")
    return {"status": os.system("harborfees8-export --code " + code)}
