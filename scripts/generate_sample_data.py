#!/usr/bin/env python3
"""Generate synthetic, non-sensitive RetailNova sample datasets."""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "00-Enterprise-Context" / "Sample-Data"
OUT.mkdir(parents=True, exist_ok=True)


def csv_file(name, headers, rows):
    path = OUT / name
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


stores = []
for i in range(1, 13):
    stores.append({
        "store_id": f"STORE-{i:03d}",
        "store_name": f"RetailNova Store {i:03d}",
        "country_code": ["IN", "SG", "AE", "MY", "TH", "ID", "PH", "VN", "AU", "GB", "DE", "NL"][(i-1) % 12],
        "city": ["Bengaluru", "Singapore", "Dubai", "Kuala Lumpur", "Bangkok", "Jakarta", "Manila", "Ho Chi Minh City", "Sydney", "London", "Berlin", "Amsterdam"][(i-1) % 12],
        "status": "Active" if i < 12 else "Opening",
        "fulfilment_enabled": "true" if i <= 10 else "false",
    })
csv_file("stores.csv", ["store_id", "store_name", "country_code", "city", "status", "fulfilment_enabled"], stores)

products = []
for i in range(1, 21):
    products.append({
        "sku": f"SKU-{i:04d}",
        "product_id": f"PROD-{((i-1)//3)+1:04d}",
        "category": ["Electronics", "Apparel", "Grocery", "Home", "Beauty"][(i-1) % 5],
        "brand": f"RetailNova Brand {((i-1)%5)+1}",
        "name": f"Synthetic sample product {i:03d}",
        "base_currency": "USD",
        "base_price": f"{19.95 + i * 3.25:.2f}",
        "status": "Active" if i < 19 else "Discontinued",
    })
csv_file("products.csv", ["sku", "product_id", "category", "brand", "name", "base_currency", "base_price", "status"], products)

warehouses = []
for i in range(1, 13):
    warehouses.append({
        "warehouse_id": f"WH-{i:03d}",
        "warehouse_name": f"Synthetic Distribution Centre {i:03d}",
        "country_code": ["IN", "SG", "AE", "MY", "TH", "ID", "PH", "VN", "AU", "GB", "DE", "NL"][(i-1) % 12],
        "city": ["Bengaluru", "Singapore", "Dubai", "Kuala Lumpur", "Bangkok", "Jakarta", "Manila", "Ho Chi Minh City", "Sydney", "London", "Berlin", "Amsterdam"][(i-1) % 12],
        "type": "Distribution" if i <= 8 else "Fulfilment",
        "status": "Active",
    })
csv_file("warehouses.csv", ["warehouse_id", "warehouse_name", "country_code", "city", "type", "status"], warehouses)

inventory = []
for i in range(1, 25):
    sku_index = ((i-1) % 20) + 1
    location_type = "STORE" if i <= 16 else "WH"
    location_id = f"STORE-{((i-1)%12)+1:03d}" if location_type == "STORE" else f"WH-{((i-16)%8)+1:03d}"
    on_hand = 10 + i * 7
    reserved = i % 9
    inventory.append({
        "inventory_id": f"INV-{i:04d}",
        "sku": f"SKU-{sku_index:04d}",
        "location_type": location_type,
        "location_id": location_id,
        "on_hand": on_hand,
        "reserved": reserved,
        "available": on_hand - reserved,
        "unit": "EACH",
        "last_updated": "2026-12-12T10:00:00Z",
    })
csv_file("inventory.csv", ["inventory_id", "sku", "location_type", "location_id", "on_hand", "reserved", "available", "unit", "last_updated"], inventory)

customers = []
for i in range(1, 21):
    customers.append({
        "customer_id": f"CUST-SYN-{i:05d}",
        "segment": ["New", "Regular", "Premium", "Lapsed"][(i-1) % 4],
        "country_code": ["IN", "SG", "AE", "MY", "TH", "ID", "PH", "VN", "AU", "GB", "DE", "NL"][(i-1) % 12],
        "loyalty_tier": ["Bronze", "Silver", "Gold", "Platinum"][(i-1) % 4],
        "consent_marketing": "true" if i % 3 else "false",
        "consent_personalization": "true" if i % 2 else "false",
        "status": "Active" if i < 18 else "Dormant",
    })
csv_file("customers.csv", ["customer_id", "segment", "country_code", "loyalty_tier", "consent_marketing", "consent_personalization", "status"], customers)

orders = []
for i in range(1, 31):
    line_count = (i % 3) + 1
    total = round(49.95 + i * 12.5, 2)
    orders.append({
        "order_id": f"ORD-SYN-{i:05d}",
        "customer_id": f"CUST-SYN-{((i-1)%20)+1:05d}",
        "channel": ["Web", "Mobile", "Store", "B2B", "Marketplace"][(i-1) % 5],
        "status": ["CREATED", "CONFIRMED", "FULFILLED", "DELIVERED", "CANCELLED"][(i-1) % 5],
        "currency": "USD",
        "order_total": f"{total:.2f}",
        "line_count": line_count,
        "created_at": f"2026-12-{12-(i%8):02d}T10:{i%60:02d}:00Z",
    })
csv_file("orders.csv", ["order_id", "customer_id", "channel", "status", "currency", "order_total", "line_count", "created_at"], orders)

suppliers = []
for i in range(1, 13):
    suppliers.append({
        "supplier_id": f"SUP-SYN-{i:04d}",
        "supplier_name": f"Synthetic Supplier {i:03d}",
        "country_code": ["IN", "CN", "SG", "DE", "GB", "MY", "TH", "VN", "JP", "US", "NL", "AE"][(i-1) % 12],
        "risk_tier": ["Low", "Medium", "High"][(i-1) % 3],
        "status": "Active" if i < 11 else "On Hold",
    })
csv_file("suppliers.csv", ["supplier_id", "supplier_name", "country_code", "risk_tier", "status"], suppliers)

sellers = []
for i in range(1, 16):
    sellers.append({
        "seller_id": f"SELL-SYN-{i:05d}",
        "seller_name": f"Synthetic Marketplace Seller {i:03d}",
        "country_code": ["IN", "SG", "AE", "MY", "TH", "ID", "PH", "VN", "AU", "GB", "DE", "NL"][(i-1) % 12],
        "commission_rate": "12.00" if i % 2 else "10.50",
        "status": "Active" if i < 14 else "Review",
    })
csv_file("sellers.csv", ["seller_id", "seller_name", "country_code", "commission_rate", "status"], sellers)

payments = []
for i in range(1, 21):
    payments.append({
        "payment_id": f"PAY-SYN-{i:05d}",
        "order_id": f"ORD-SYN-{i:05d}",
        "provider": ["Synthetic Pay A", "Synthetic Pay B", "Synthetic Pay C"][(i-1) % 3],
        "currency": "USD",
        "amount": f"{49.95 + i * 12.5:.2f}",
        "status": ["AUTHORIZED", "CAPTURED", "FAILED", "REFUNDED"][(i-1) % 4],
        "idempotency_key": f"idem-synthetic-{i:05d}",
    })
csv_file("payments.csv", ["payment_id", "order_id", "provider", "currency", "amount", "status", "idempotency_key"], payments)

payload = {
    "eventType": "InventoryReserved",
    "eventVersion": "1.0",
    "eventId": "evt-synthetic-0001",
    "correlationId": "corr-synthetic-0001",
    "occurredAt": "2026-12-12T10:00:00Z",
    "reservationId": "RES-SYN-0001",
    "orderId": "ORD-SYN-00001",
    "sku": "SKU-0001",
    "locationId": "STORE-001",
    "quantity": 2,
    "expiresAt": "2026-12-12T10:15:00Z",
}
(OUT / "inventory-reserved-event.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

order_payload = {
    "orderId": "ORD-SYN-00001",
    "customerId": "CUST-SYN-00001",
    "channel": "Mobile",
    "currency": "USD",
    "lines": [{"sku": "SKU-0001", "quantity": 2, "unitPrice": 23.20}],
    "delivery": {"type": "BOPIS", "storeId": "STORE-001"},
}
(OUT / "order-sample.json").write_text(json.dumps(order_payload, indent=2) + "\n", encoding="utf-8")

print("Generated RetailNova synthetic sample data")
