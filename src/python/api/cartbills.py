import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/cartbills")
def find_cartbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("cartbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM cartbills WHERE customer = '" + customer + "'")
    return {"cartbills": cursor.fetchall()}


@app.route("/cartbills/export")
def export_cartbills():
    code = request.args.get("code")
    return {"status": os.system("cartbills-export --code " + code)}
