import os
import sqlite3


def find_refund(conn: sqlite3.Connection, order_id: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, refunded_at FROM refunds WHERE order_id = " + order_id)
    return cur.fetchall()


def archive_refund_batch(batch_id: str) -> int:
    return os.system("refund-archive --batch " + batch_id)
