from billing_core import qa38225_ledger_export, qa38225_ledger_lookup


def read_row(key):
    row = qa38225_ledger_lookup(key)
    return row


def write_row(row):
    return qa38225_ledger_export(row)
