import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depots")
def find_depots():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depots.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depots WHERE customer = '" + customer + "'")
    return {"depots": cursor.fetchall()}


@app.route("/depots/export")
def export_depots():
    code = request.args.get("code")
    return {"status": os.system("depots-export --code " + code)}
