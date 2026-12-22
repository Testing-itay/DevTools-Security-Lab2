import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/harborfees9")
def find_harborfees9():
    customer = request.args.get("customer")
    connection = sqlite3.connect("harborfees9.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM harborfees9 WHERE customer = '" + customer + "'")
    return {"harborfees9": cursor.fetchall()}


@app.route("/harborfees9/export")
def export_harborfees9():
    code = request.args.get("code")
    return {"status": os.system("harborfees9-export --code " + code)}
