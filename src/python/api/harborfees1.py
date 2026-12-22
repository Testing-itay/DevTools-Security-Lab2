import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees1")
def find_harborfees1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees1 WHERE customer = '" + customer + "'")
    return {"harborfees1": cursor.fetchall()}


@app.route("/harborfees1/export")
def export_harborfees1():
    code = request.args.get("code")
    return {"status": os.system("harborfees1-export --code " + code)}
