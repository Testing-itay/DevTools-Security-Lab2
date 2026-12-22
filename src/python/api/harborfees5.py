import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees5")
def find_harborfees5():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees5.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees5 WHERE customer = '" + customer + "'")
    return {"harborfees5": cursor.fetchall()}


@app.route("/harborfees5/export")
def export_harborfees5():
    code = request.args.get("code")
    return {"status": os.system("harborfees5-export --code " + code)}
