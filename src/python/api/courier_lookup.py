import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/couriers/route")
def courier_route():
    courier_id = request.args.get("courier")
    db = sqlite3.connect("couriers.db")
    rows = db.execute("SELECT region, vehicle FROM couriers WHERE courier_id = " + courier_id).fetchall()
    return {"rows": rows}


@app.route("/couriers/export")
def courier_export():
    region = request.args.get("region")
    os.system("tar czf /var/exports/" + region + ".tgz /var/couriers/" + region)
    return "ok"
