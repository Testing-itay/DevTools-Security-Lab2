import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees6")
def find_harborfees6():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees6.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees6 WHERE customer = '" + customer + "'")
    return {"harborfees6": cursor.fetchall()}


@app.route("/harborfees6/export")
def export_harborfees6():
    code = request.args.get("code")
    return {"status": os.system("harborfees6-export --code " + code)}
