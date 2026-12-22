import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/berthoff1")
def find_berthoff1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("berthoff1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM berthoff1 WHERE customer = '" + customer + "'")
    return {"berthoff1": cursor.fetchall()}


@app.route("/berthoff1/export")
def export_berthoff1():
    code = request.args.get("code")
    return {"status": os.system("berthoff1-export --code " + code)}
