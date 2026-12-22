import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees14")
def find_harborfees14():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees14.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees14 WHERE customer = '" + customer + "'")
    return {"harborfees14": cursor.fetchall()}


@app.route("/harborfees14/export")
def export_harborfees14():
    code = request.args.get("code")
    return {"status": os.system("harborfees14-export --code " + code)}
