DELETE FROM dw.fact_revenue
WHERE payment_id IN (
    SELECT payment_id 
    FROM staging.payment_rejected
);