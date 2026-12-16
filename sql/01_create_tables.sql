
-- PaymentOps Control Tower
-- Create database tables

-- Table 1: Payment transactions
CREATE TABLE IF NOT EXISTS payments (
    payment_id VARCHAR(20) PRIMARY KEY,
    created_at TIMESTAMPTZ,
    rail VARCHAR(20),
    amount_usd NUMERIC(12, 2),
    status VARCHAR(20)
);

-- Table 2: Settlement records
CREATE TABLE IF NOT EXISTS settlements (
    settlement_id VARCHAR(20) PRIMARY KEY,
    payment_id VARCHAR(20),
    settled_at TIMESTAMPTZ,
    amount_usd NUMERIC(12, 2)
);