import os
import sqlite3


def lookup_ledger_entry(conn: sqlite3.Connection, account_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, posted_at FROM ledger_entries WHERE account_id = " + account_id)
    return cur.fetchall()


def export_ledger_report(account_id: str) -> int:
    return os.system("ledger-export --account " + account_id)
