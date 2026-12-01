-- Seller Analysis

-- 11. Top 10 sellers by product revenue
SELECT
    s.seller_id,
    s.seller_zip_code_prefix,
    s.seller_city,
    s.seller_state,
    SUM(oi.price) AS total_revenue
FROM sellers AS s
JOIN order_items AS oi
    ON s.seller_id = oi.seller_id
JOIN orders AS o
    ON oi.order_id = o.order_id
WHERE o.order_status NOT IN ('canceled', 'unavailable')
GROUP BY
    s.seller_id,
    s.seller_zip_code_prefix,
    s.seller_city,
    s.seller_state
ORDER BY total_revenue DESC
LIMIT 10;

-- 12. Top 10 sellers by number of orders
SELECT
    s.seller_id,
    s.seller_zip_code_prefix,
    s.seller_city,
    s.seller_state,
    COUNT(DISTINCT oi.order_id) AS total_orders
FROM sellers AS s
JOIN order_items AS oi
    ON s.seller_id = oi.seller_id
JOIN orders AS o
    ON oi.order_id = o.order_id
WHERE o.order_status NOT IN ('canceled', 'unavailable')
GROUP BY
    s.seller_id,
    s.seller_zip_code_prefix,
    s.seller_city,
    s.seller_state
ORDER BY total_orders DESC
LIMIT 10;

-- 13. Average review rating per seller
-- Deduplicate seller/order pairs so multiple items from one seller in an order
-- do not give that order's review extra weight.
WITH seller_order_reviews AS (
    SELECT DISTINCT
        oi.seller_id,
        o.order_id,
        ore.review_score
    FROM order_items AS oi
    JOIN orders AS o
        ON oi.order_id = o.order_id
    JOIN order_reviews AS ore
        ON o.order_id = ore.order_id
    WHERE o.order_status = 'delivered'
      AND ore.review_score IS NOT NULL
)
SELECT
    seller_id,
    COUNT(*) AS reviewed_orders,
    ROUND(AVG(review_score), 2) AS avg_rating_out_of_5
FROM seller_order_reviews
GROUP BY seller_id
ORDER BY reviewed_orders DESC, avg_rating_out_of_5 DESC;

-- 14. Seller distribution by state
SELECT
    s.seller_state,
    COUNT(*) AS total_sellers,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS seller_distribution_pct
FROM sellers AS s
GROUP BY s.seller_state
ORDER BY seller_distribution_pct DESC;

-- 15. Average delivery time per seller
-- Deduplicate seller/order pairs so multi-item orders count once per seller.
WITH seller_order_delivery AS (
    SELECT DISTINCT
        oi.seller_id,
        o.order_id,
        DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp) AS delivery_days
    FROM order_items AS oi
    JOIN orders AS o
        ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
)
SELECT
    seller_id,
    ROUND(AVG(delivery_days), 0) AS avg_delivery_days
FROM seller_order_delivery
GROUP BY seller_id
ORDER BY avg_delivery_days;
