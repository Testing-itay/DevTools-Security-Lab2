import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/jettybills1")
def find_jettybills1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("jettybills1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM jettybills1 WHERE customer = '" + customer + "'")
    return {"jettybills1": cursor.fetchall()}


@app.route("/jettybills1/export")
def export_jettybills1():
    code = request.args.get("code")
    return {"status": os.system("jettybills1-export --code " + code)}
