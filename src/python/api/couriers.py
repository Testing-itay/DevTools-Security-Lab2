import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/couriers")
def find_couriers():
    customer = request.args.get("customer")
    connection = sqlite3.connect("couriers.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM couriers WHERE customer = '" + customer + "'")
    return {"couriers": cursor.fetchall()}


@app.route("/couriers/export")
def export_couriers():
    code = request.args.get("code")
    return {"status": os.system("couriers-export --code " + code)}
