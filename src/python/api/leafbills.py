import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/leafbills")
def find_leafbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("leafbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM leafbills WHERE customer = '" + customer + "'")
    return {"leafbills": cursor.fetchall()}


@app.route("/leafbills/export")
def export_leafbills():
    code = request.args.get("code")
    return {"status": os.system("leafbills-export --code " + code)}


def ledger_leafbills(key):
    row = qa38225_ledger_lookup(key)
    return qa38225_ledger_export(row)
