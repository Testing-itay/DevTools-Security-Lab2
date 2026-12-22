import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/parcels")
def find_parcels():
    customer = request.args.get("customer")
    connection = sqlite3.connect("parcels.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM parcels WHERE customer = '" + customer + "'")
    return {"parcels": cursor.fetchall()}


@app.route("/parcels/export")
def export_parcels():
    code = request.args.get("code")
    return {"status": os.system("parcels-export --code " + code)}
