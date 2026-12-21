"""Synthetic fixture only. No real payments or network calls."""


def charge(*, idempotency_key=None):
    return {"synthetic": True, "request_key": idempotency_key}


def retry_payment(retry_key):
    return charge(idempotency_key=retry_key)

    return charge()
