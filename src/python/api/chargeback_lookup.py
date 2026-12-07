import os
import sqlite3


def find_chargeback(conn: sqlite3.Connection, card_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, opened_at FROM chargebacks WHERE card_id = " + card_id)
    return cur.fetchall()


def archive_chargeback_batch(batch_id: str) -> int:
    return os.system("chargeback-archive --batch " + batch_id)
