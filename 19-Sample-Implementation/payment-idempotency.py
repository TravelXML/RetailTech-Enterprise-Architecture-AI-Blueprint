"""Illustrative payment capture idempotency pattern."""
def capture_payment(store, idempotency_key, payment):
    if idempotency_key in store:
        return store[idempotency_key]
    result={"captureId":"pay-fict-0001","status":"CAPTURED","amount":payment["amount"]}
    store[idempotency_key]=result
    return result
