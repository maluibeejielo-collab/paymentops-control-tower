
-- PaymentOps Control Tower
-- Reconciliation exception detection

CREATE OR REPLACE VIEW vw_reconciliation_exceptions AS

SELECT
    COALESCE(p.payment_id, s.payment_id) AS payment_id,

    CASE
        WHEN p.payment_id IS NULL
            THEN 'ORPHAN_SETTLEMENT'
        WHEN s.payment_id IS NULL
            THEN 'MISSING_SETTLEMENT'
        WHEN p.amount_usd <> s.amount_usd
            THEN 'AMOUNT_MISMATCH'
    END AS exception_type,

    p.amount_usd AS payment_amount,
    s.amount_usd AS settlement_amount,
    p.amount_usd - s.amount_usd AS difference

FROM payments p

FULL OUTER JOIN settlements s
    ON p.payment_id = s.payment_id

WHERE
    p.payment_id IS NULL
    OR (
        p.status = 'SETTLED'
        AND s.payment_id IS NULL
    )
    OR p.amount_usd <> s.amount_usd;
