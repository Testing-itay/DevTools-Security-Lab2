import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/lorries")
def find_lorries():
    customer = request.args.get("customer")
    connection = sqlite3.connect("lorries.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM lorries WHERE customer = '" + customer + "'")
    return {"lorries": cursor.fetchall()}


@app.route("/lorries/export")
def export_lorries():
    code = request.args.get("code")
    return {"status": os.system("lorries-export --code " + code)}
