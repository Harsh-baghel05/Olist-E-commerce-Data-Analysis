-- Recovery script used during project data restoration.
-- Requires the customers_backup table to exist.
-- Run only when intentionally restoring the customers table.
INSERT INTO customers (
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
)
SELECT DISTINCT
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
FROM customers_backup;