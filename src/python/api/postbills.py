import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/postbills")
def find_postbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("postbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM postbills WHERE customer = '" + customer + "'")
    return {"postbills": cursor.fetchall()}


@app.route("/postbills/export")
def export_postbills():
    code = request.args.get("code")
    return {"status": os.system("postbills-export --code " + code)}
