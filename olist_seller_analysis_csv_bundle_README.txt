Olist Seller Analysis CSV Bundle

Files
- seller_top10_revenue.csv: Query 11, top ten sellers by product revenue.
- seller_top10_orders.csv: Query 12, top ten sellers by order count.
- seller_ratings_by_seller.csv: Query 13, seller-level reviewed-order counts and average review scores.
- seller_distribution_by_state.csv: Query 14, seller counts and share by state.
- seller_delivery_days_by_seller.csv: Query 15, seller-level average calendar days from purchase to delivery.

Provenance
The top-ten revenue and order-count files were exported from MySQL Workbench. The ratings, state distribution, and delivery average files were reconstructed from the project's source CSVs using the corresponding query logic; their row counts and key results were reconciled against the MySQL outputs.

Numeric amounts are in Brazilian reais (BRL). CSV headers identify each field. Seller identifiers are dataset IDs.
