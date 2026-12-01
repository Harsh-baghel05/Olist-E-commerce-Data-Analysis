# Olist Seller Performance Summary

This report summarizes seller queries 11–15 from the accompanying CSV exports.

## Revenue and order volume

- The leading seller by product revenue is `4869f7a5dfa277a7dca6462dcf3b52b2` in Guariba, SP, at **R$229,237.63**.
- The top ten sellers sum to **R$1,781,770.06** in product revenue.
- The leading seller by order count is `6560211a19b47992c3666cc44a7e94c0` in São Paulo, with **1,847 orders**.
- The top revenue and order-count leaders are different sellers. Seller `4a3ca9315b744ce9f8e9374361493884` appears in both top-ten lists.

## Ratings

- **2,965 sellers** have reviewed delivered orders in the seller-level ratings export.
- The unweighted mean of their seller-level average ratings is **4.18/5**. This gives each seller equal weight regardless of review count; it is not the average across all individual reviews.
- Among sellers with at least 100 reviewed orders, the highest average is **4.64/5** (seller `ac3508719a1d8f5b7614b798f70af136`, 100 reviewed orders). The lowest is **2.39/5** (seller `1ca7077d890b907f89be8c954a02686a`, 107 reviewed orders).

## Geographic concentration

- The state distribution covers **3,095 sellers across 23 states**.
- São Paulo has **1,849 sellers (59.74%)**. Paraná is next with **349 (11.28%)**, followed by Minas Gerais with **244 (7.88%)**.

## Delivery time

- **2,970 sellers** have delivered orders in the delivery export.
- The mean of the seller-level average calendar delivery times is **12.19 days**; the median seller-level average is **11 days**.
- Seller-level average values range from **1 to 190 days**. The maximum may reflect a long-tail or exceptional case and should be investigated before using it as a typical benchmark.

## Method and caveats

Revenue is product revenue and excludes freight. Rating results deduplicate seller/order pairs before aggregation. Delivery time uses calendar-day differences from purchase to delivery and averages at seller level; the summary above does not weight sellers by order volume. The top-ten revenue and order-count CSVs were exported from MySQL Workbench. Ratings, state distribution, and delivery averages were reconstructed from the project's source CSVs using the corresponding query logic and reconciled against MySQL result counts and key values.

## Source files

- `seller_top10_revenue.csv`
- `seller_top10_orders.csv`
- `seller_ratings_by_seller.csv`
- `seller_distribution_by_state.csv`
- `seller_delivery_days_by_seller.csv`
