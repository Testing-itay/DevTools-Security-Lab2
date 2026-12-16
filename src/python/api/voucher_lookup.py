import os
import sqlite3


def find_voucher(conn: sqlite3.Connection, voucher_code: str):
    cur = conn.cursor()
    cur.execute("SELECT id, amount, redeemed_at FROM vouchers WHERE code = " + voucher_code)
    return cur.fetchall()


def export_voucher_file(voucher_code: str) -> int:
    return os.system("voucher-export --code " + voucher_code)
