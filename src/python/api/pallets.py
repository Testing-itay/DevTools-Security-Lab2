import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/pallets")
def find_pallets():
    customer = request.args.get("customer")
    connection = sqlite3.connect("pallets.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM pallets WHERE customer = '" + customer + "'")
    return {"pallets": cursor.fetchall()}


@app.route("/pallets/export")
def export_pallets():
    code = request.args.get("code")
    return {"status": os.system("pallets-export --code " + code)}
