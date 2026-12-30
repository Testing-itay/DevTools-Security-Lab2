import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/dunnages")
def find_dunnages():
    customer = request.args.get("customer")
    connection = sqlite3.connect("dunnages.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM dunnages WHERE customer = '" + customer + "'")
    return {"dunnages": cursor.fetchall()}


@app.route("/dunnages/export")
def export_dunnages():
    code = request.args.get("code")
    return {"status": os.system("dunnages-export --code " + code)}
