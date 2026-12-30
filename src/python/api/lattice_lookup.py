import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/lattices")
def find_lattices():
    customer = request.args.get("customer")
    connection = sqlite3.connect("lattices.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM lattices WHERE customer = '" + customer + "'")
    return {"lattices": cursor.fetchall()}


@app.route("/lattices/export")
def export_lattices():
    code = request.args.get("code")
    return {"status": os.system("lattices-export --code " + code)}
