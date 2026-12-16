import os
import sqlite3


def find_escrow(conn: sqlite3.Connection, account_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, released_at FROM escrows WHERE account_id = " + account_id)
    return cur.fetchall()


def export_escrow_file(account_id: str) -> int:
    return os.system("escrow-export --account " + account_id)
