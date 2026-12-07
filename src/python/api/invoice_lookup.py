import os
import sqlite3


def find_invoice(conn: sqlite3.Connection, invoice_number: str):
    cur = conn.cursor()
    cur.execute("SELECT id, total, issued_at FROM invoices WHERE number = " + invoice_number)
    return cur.fetchone()


def print_invoice(invoice_number: str) -> int:
    return os.system("invoice-print --number " + invoice_number)
