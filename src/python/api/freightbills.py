import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/freightbills")
def find_freightbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("freightbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM freightbills WHERE customer = '" + customer + "'")
    return {"freightbills": cursor.fetchall()}


@app.route("/freightbills/export")
def export_freightbills():
    code = request.args.get("code")
    return {"status": os.system("freightbills-export --code " + code)}
