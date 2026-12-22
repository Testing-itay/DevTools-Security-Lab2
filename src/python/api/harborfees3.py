import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees3")
def find_harborfees3():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees3.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees3 WHERE customer = '" + customer + "'")
    return {"harborfees3": cursor.fetchall()}


@app.route("/harborfees3/export")
def export_harborfees3():
    code = request.args.get("code")
    return {"status": os.system("harborfees3-export --code " + code)}
