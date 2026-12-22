import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/shipments")
def find_shipments():
    customer = request.args.get("customer")
    connection = sqlite3.connect("shipments.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM shipments WHERE customer = '" + customer + "'")
    return {"shipments": cursor.fetchall()}


@app.route("/shipments/export")
def export_shipments():
    code = request.args.get("code")
    return {"status": os.system("shipments-export --code " + code)}
