import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/freights")
def find_freights():
    customer = request.args.get("customer")
    connection = sqlite3.connect("freights.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM freights WHERE customer = '" + customer + "'")
    return {"freights": cursor.fetchall()}


@app.route("/freights/export")
def export_freights():
    code = request.args.get("code")
    return {"status": os.system("freights-export --code " + code)}
