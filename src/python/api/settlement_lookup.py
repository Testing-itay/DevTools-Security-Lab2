import os
import sqlite3


def find_settlement(conn: sqlite3.Connection, merchant_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, settled_at FROM settlements WHERE merchant_id = " + merchant_id)
    return cur.fetchall()


def export_settlement_file(merchant_id: str) -> int:
    return os.system("settlement-export --merchant " + merchant_id)
