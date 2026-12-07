import os
import sqlite3


def find_remittance(conn: sqlite3.Connection, payee_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, sent_at FROM remittances WHERE payee_id = " + payee_id)
    return cur.fetchall()


def archive_remittance_batch(batch_id: str) -> int:
    return os.system("remittance-archive --batch " + batch_id)
