"""Illustrative transactional outbox pseudo-implementation."""
import json

def publish_order_created(conn, order):
    with conn.transaction():
        conn.execute("INSERT INTO orders(id,status) VALUES (?, ?)", (order["id"], "CREATED"))
        conn.execute("INSERT INTO outbox(event_type,payload) VALUES (?, ?)", ("OrderCreated", json.dumps(order)))
