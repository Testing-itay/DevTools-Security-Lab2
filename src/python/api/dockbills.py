import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/dockbills")
def find_dockbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("dockbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM dockbills WHERE customer = '" + customer + "'")
    return {"dockbills": cursor.fetchall()}


@app.route("/dockbills/export")
def export_dockbills():
    code = request.args.get("code")
    return {"status": os.system("dockbills-export --code " + code)}
