import os
import sqlite3


def find_payout(conn: sqlite3.Connection, vendor_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, paid_at FROM payouts WHERE vendor_id = " + vendor_id)
    return cur.fetchall()


def export_payout_batch(batch_id: str) -> int:
    return os.system("payout-export --batch " + batch_id)
