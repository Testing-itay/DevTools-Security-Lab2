import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/orders")
def order_lookup():
    customer = request.args.get("customer")
    connection = sqlite3.connect("orders.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM orders WHERE customer = '" + customer + "'")
    return {"orders": cursor.fetchall()}
