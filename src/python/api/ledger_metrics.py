from acme.telemetry import record_ledger_metric


def count_ledger_lookup(account_id):
    record_ledger_metric("ledger.lookup", account_id)
    return account_id
