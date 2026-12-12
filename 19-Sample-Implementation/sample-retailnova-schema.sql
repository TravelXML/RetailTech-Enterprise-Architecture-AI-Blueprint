-- Fictional RetailNova SQL schema example
CREATE TABLE IF NOT EXISTS stores (
    store_id VARCHAR(12) PRIMARY KEY,
    store_name VARCHAR(100) NOT NULL,
    country_code CHAR(2) NOT NULL,
    status VARCHAR(20) NOT NULL,
    fulfilment_enabled BOOLEAN NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    sku VARCHAR(12) PRIMARY KEY,
    product_id VARCHAR(12) NOT NULL,
    category VARCHAR(50) NOT NULL,
    brand VARCHAR(100) NOT NULL,
    name VARCHAR(150) NOT NULL,
    base_price NUMERIC(12,2) NOT NULL,
    status VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS inventory (
    inventory_id VARCHAR(12) PRIMARY KEY,
    sku VARCHAR(12) NOT NULL REFERENCES products(sku),
    location_type VARCHAR(10) NOT NULL,
    location_id VARCHAR(12) NOT NULL,
    on_hand INTEGER NOT NULL,
    reserved INTEGER NOT NULL,
    available INTEGER NOT NULL,
    last_updated TIMESTAMPTZ NOT NULL,
    CONSTRAINT inventory_available_check CHECK (available = on_hand - reserved)
);

CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(24) PRIMARY KEY,
    segment VARCHAR(20) NOT NULL,
    country_code CHAR(2) NOT NULL,
    loyalty_tier VARCHAR(20) NOT NULL,
    consent_marketing BOOLEAN NOT NULL,
    consent_personalization BOOLEAN NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(24) PRIMARY KEY,
    customer_id VARCHAR(24) NOT NULL REFERENCES customers(customer_id),
    channel VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL,
    currency CHAR(3) NOT NULL,
    order_total NUMERIC(12,2) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL
);
