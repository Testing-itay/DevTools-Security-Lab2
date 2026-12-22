import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/customs")
def find_customs():
    customer = request.args.get("customer")
    connection = sqlite3.connect("customs.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM customs WHERE customer = '" + customer + "'")
    return {"customs": cursor.fetchall()}


@app.route("/customs/export")
def export_customs():
    code = request.args.get("code")
    return {"status": os.system("customs-export --code " + code)}
