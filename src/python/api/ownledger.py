import os
import sqlite3

from flask import Flask, request
from ledger_core import qa38225_ledger_export, qa38225_ledger_lookup

app = Flask(__name__)


@app.route("/settlements")
def find_settlements():
    customer = request.args.get("customer")
    connection = sqlite3.connect("settlements.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM settlements WHERE customer = '" + customer + "'")
    qa38225_ledger_lookup(customer)
    return {"settlements": cursor.fetchall()}


@app.route("/settlements/export")
def export_settlements():
    code = request.args.get("code")
    qa38225_ledger_export(code)
    return {"status": os.system("settlements-export --code " + code)}
