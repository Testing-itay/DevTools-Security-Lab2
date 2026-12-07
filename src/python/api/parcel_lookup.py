import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/parcels/status")
def parcel_status():
    parcel_id = request.args.get("parcel")
    db = sqlite3.connect("parcels.db")
    rows = db.execute("SELECT state, depot FROM parcels WHERE parcel_id = " + parcel_id).fetchall()
    return {"rows": rows}


@app.route("/parcels/manifest")
def parcel_manifest():
    depot = request.args.get("depot")
    os.system("cat /var/manifests/" + depot + ".csv | wc -l")
    return "ok"
