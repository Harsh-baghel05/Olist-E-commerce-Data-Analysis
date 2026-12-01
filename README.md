# Olist E-Commerce Data Analysis

An end-to-end data analytics project using the Olist Brazilian E-Commerce Public Dataset. This project analyzes sales performance, customer behavior, seller performance, delivery outcomes, and payment patterns using SQL, Python, and Power BI.

## Project Overview

- **Dataset:** Olist Brazilian E-Commerce Public Dataset
- **Period:** 2016–2018
- **Source tables:** 9 CSV datasets
- **Database:** MySQL
- **Programming:** Python
- **Visualization:** Power BI, Matplotlib, Seaborn, Plotly

## Technology Stack

- **Database:** MySQL
- **Programming Language:** Python
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, Plotly
- **Development Tools:** Jupyter Notebook, MySQL Workbench, VS Code
- **Reporting:** Power BI and PDF reports

## Project Structure

```text
E-Commerce analytics/
│
├── CSV files/
│   ├── Original Olist dataset CSV files
│   ├── Python-generated analysis CSV files
│   └── Seller analysis CSV files
│
├── SQL/
│   ├── advance_matrix.sql
│   ├── customer_analysis.sql
│   ├── customer_recovery.sql
│   ├── delivary_analysis.sql
│   ├── payment_analysis.sql
│   ├── sales_analysis.sql
│   └── seller_analysis.sql
│
├── images/
│   └── Analysis charts and visualizations
│
├── PDF/
│   ├── olist_e_commerce_dashboard.pdf
│   ├── olist_e_commerce_dashboard_seller_sql_appendix.pdf
│   └── olist_query.pdf
│
├── build_notebook_inputs.py
├── olist_analysis.ipynb
├── Olist_Ecommerce_Analytics.pbix
├── brazil-states.geojson
├── product_category_name_translation.csv
├── seller_analysis_summary.md
├── olist_seller_analysis_csv_bundle_README.txt
├── requirements.txt
├── .gitignore
└── README.md
```

The `.venv/` directory is used locally and excluded from GitHub through `.gitignore`.

## Analysis Areas

### 1. Sales Analysis

- Monthly sales and revenue trends
- Product category performance
- Top-selling products and sellers
- Order volume and revenue analysis

### 2. Customer Analysis

- Customer distribution across Brazilian states
- One-time versus repeat purchasing behavior
- RFM customer segmentation
- Cohort retention analysis

### 3. Seller Analysis

- Top 10 sellers by product revenue
- Top 10 sellers by order count
- Seller ratings and review performance
- Seller distribution by state
- Average delivery time by seller

### 4. Delivery Analysis

- Delivery time analysis
- Estimated versus actual delivery performance
- Relationship between delivery delays and customer reviews

### 5. Payment Analysis

- Payment method distribution
- Installment analysis
- Payment value analysis

## Selected Business Findings

- Approximately **96.96% of customers** made only one purchase.
- Late deliveries had substantially lower average review scores than on-time or early deliveries.
- São Paulo accounts for **1,849 of 3,095 sellers (59.74%)**.
- The leading seller by product revenue generated **R$229,237.63**.
- The leading seller by order count handled **1,847 orders**.

See `seller_analysis_summary.md` for seller calculation definitions and methodology.

## Project Workflow

1. **Data Preparation:** Loaded the original Olist CSV datasets into MySQL and prepared the data for analysis.
2. **SQL Analysis:** Used joins, aggregations, CTEs, window functions, and subqueries to answer business questions.
3. **Python Analysis:** Used Pandas and NumPy for data preparation and Matplotlib, Seaborn, and Plotly for visualizations.
4. **Power BI Dashboard:** Developed an interactive dashboard covering sales, customers, sellers, delivery, and payments.
5. **Reporting:** Prepared PDF reports and exported CSV files containing analysis results.

## Run the Python Analysis

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "E-Commerce analytics"
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Generate notebook input files

```powershell
.\.venv\Scripts\python.exe build_notebook_inputs.py
```

### 5. Launch Jupyter Notebook

```powershell
.\.venv\Scripts\jupyter.exe notebook olist_analysis.ipynb
```

The notebook uses generated CSV files for its visualizations. The Brazil state boundary file is `brazil-states.geojson`.

**Note:** The category translation CSV is also retained in the project root because the current Python script reads it from that location.

## Power BI Dashboard

The project includes an interactive Power BI dashboard and PDF exports.

- `PDF/olist_e_commerce_dashboard.pdf`
- `PDF/olist_e_commerce_dashboard_seller_sql_appendix.pdf`

[View the Interactive Power BI Dashboard](https://drive.google.com/file/d/11Nj48oXJkPfrZ2AzVTIrTrXHi6Yw7BOJ/view?usp=sharing)

## Seller Analysis CSV Files

The five seller-analysis CSV files are available in `CSV files/`:

- `seller_top10_revenue.csv`
- `seller_top10_orders.csv`
- `seller_ratings_by_seller.csv`
- `seller_distribution_by_state.csv`
- `seller_delivery_days_by_seller.csv`

The top-ten revenue and order-count files were exported from MySQL Workbench. The seller ratings, state distribution, and delivery averages were reconstructed from source CSVs using corresponding query logic and reconciled against MySQL results.

All monetary amounts are in Brazilian reais (BRL).

## Key Project Objectives

- Analyze e-commerce sales and customer purchasing behavior.
- Identify high-performing product categories and sellers.
- Understand customer retention and repeat purchasing.
- Evaluate delivery performance and its relationship with customer satisfaction.
- Build meaningful visualizations and business insights from real-world data.

---

**Project:** Olist E-Commerce Data Analysis  
**Tools:** MySQL | Python | Pandas | NumPy | Power BI | Jupyter Notebook
