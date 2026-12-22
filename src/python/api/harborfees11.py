import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees11")
def find_harborfees11():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees11.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees11 WHERE customer = '" + customer + "'")
    return {"harborfees11": cursor.fetchall()}


@app.route("/harborfees11/export")
def export_harborfees11():
    code = request.args.get("code")
    return {"status": os.system("harborfees11-export --code " + code)}
