# Vendor Performance & Inventory Analysis

An end-to-end data analytics project that brings together transactional sales, purchasing, vendor, pricing and inventory data to examine supplier performance, product-level sales, purchasing behaviour and inventory movement.

The workflow moves from raw CSV ingestion to a SQLite analytical database, SQL-based data preparation, Python exploratory analysis and a Power BI dashboard. The goal is to turn operational data into business-focused analysis that can support purchasing, pricing, supplier-management and inventory-planning decisions.

![Vendor Performance Power BI Dashboard](vendor_readme_assets/dashboard.png)

## Project at a glance

| Area | Scope |
|---|---|
| Sales data | 12,825,363 transaction records |
| Purchase data | 2,372,474 purchase records |
| Source tables | 6 raw tables |
| Analytical dataset | 10,692 vendor–brand rows in the generated summary table |
| Core tools | Python, Pandas, SQL, SQLite, SQLAlchemy, Power BI and DAX |

## Business objectives

The analysis was designed to answer practical questions about vendor and inventory performance:

1. Which vendors and brands contribute the most to sales?
2. How is procurement distributed across vendors, and how concentrated are purchases among the largest suppliers?
3. Which brands combine relatively low sales with higher profit-margin values and may merit a pricing, promotion or distribution review?
4. How do unit purchase prices vary across small, medium and large purchase-quantity groups?
5. Which vendors have lower sales-to-purchase quantity ratios that may indicate products requiring closer stock review?
6. What is the estimated value of purchased quantities that exceed sold quantities, and which vendors contribute most to that estimate?

## Technology stack

- **Python:** Pandas, NumPy, Matplotlib, Seaborn and SciPy
- **SQL:** joins, common table expressions (CTEs), aggregations, grouping and filtering
- **Database:** SQLite
- **Database integration:** SQLAlchemy and Python's `sqlite3` module
- **Business intelligence:** Microsoft Power BI and DAX
- **Development environment:** Jupyter Notebook

## Analytical workflow

```text
Raw CSV files
     │
     ▼
Python data ingestion
(Pandas + SQLAlchemy)
     │
     ▼
SQLite database
(6 source tables)
     │
     ▼
SQL exploration and aggregation
(CTEs, joins, GROUP BY)
     │
     ▼
Vendor–brand analytical table
     │
     ▼
Python data preparation and EDA
     │
     ├── Descriptive statistics
     ├── Distribution and outlier analysis
     ├── Correlation analysis
     ├── Vendor and brand performance
     ├── Purchase-quantity / unit-price analysis
     ├── Inventory movement indicators
     └── Statistical comparisons
     │
     ▼
Power BI dashboard and business recommendations
```

## Data overview

The ingestion workflow loads six source datasets into SQLite. The database exploration notebook inspects their schemas, row counts and sample records.

| Table | Rows | Description |
|---|---:|---|
| `sales` | 12,825,363 | Sales transactions, product details, quantities, sales values and excise tax |
| `purchases` | 2,372,474 | Purchase transactions, vendors, purchase quantities, unit costs and purchase values |
| `begin_inventory` | 206,529 | Beginning inventory by store and product |
| `end_inventory` | 224,489 | Ending inventory by store and product |
| `purchase_prices` | 12,261 | Product pricing, volume, classification and vendor information |
| `vendor_invoice` | 5,543 | Vendor invoice, purchase-order and freight information |

The SQL/EDA workflow creates a derived `vendor_sales_summary` table at vendor–brand level. It brings together purchase aggregates, sales aggregates, product pricing attributes and vendor freight information for downstream analysis. The executed notebook contains 10,692 rows in this summary table.

> The source CSV files are not included in this repository. Place the required source files in the `data/` directory before running the ingestion workflow.

## Data preparation and feature engineering

The notebooks prepare the vendor–brand dataset for analysis by:

- Converting product volume to a numeric field.
- Standardizing vendor-name whitespace.
- Handling missing values in the derived analytical dataset.
- Creating purchase-based gross-profit and profit-margin measures.
- Calculating sales-to-purchase quantity and sales-to-purchase value ratios.
- Deriving unit purchase price and purchase-quantity groups for bulk-purchasing analysis.
- Creating an estimated unsold-inventory value for vendor-level comparisons.

### Derived measures used in the analysis

| Measure | Calculation / purpose |
|---|---|
| Gross profit | `TotalSalesDollars - TotalPurchaseDollars` |
| Profit margin | `GrossProfit / TotalSalesDollars × 100` |
| Unit purchase price | `TotalPurchaseDollars / TotalPurchaseQuantity` |
| Sales-to-purchase quantity ratio | `TotalSalesQuantity / TotalPurchaseQuantity` |
| Sales-to-purchase value ratio | `TotalSalesDollars / TotalPurchaseDollars` |
| Estimated unsold inventory value | `(TotalPurchaseQuantity - TotalSalesQuantity) × PurchasePrice` |

These are project-level analytical measures derived from the available fields and are used to compare vendor–brand records and identify areas for further business investigation.

## Exploratory and business analysis

### 1. Vendor and brand sales performance

Aggregates sales dollars by vendor and product description to identify the leading contributors to sales. The notebook visualizes the top vendors and top brands using horizontal bar charts.

### 2. Procurement contribution and supplier concentration

Aggregates purchase value by vendor, calculates each vendor's percentage contribution to total purchases and visualizes the leading suppliers with a Pareto-style chart and contribution donut chart.

### 3. Low-sales, high-margin brand screening

Groups the data by product description and compares aggregated sales with average profit margin. Quantile-based thresholds are used to identify products for further pricing, promotion, availability or distribution review.

### 4. Bulk purchasing and unit-price analysis

Calculates unit purchase price and divides purchase quantities into small, medium and large groups using quantile-based bins. The analysis compares average unit prices and uses a boxplot to visualize the distribution across groups.

### 5. Inventory movement indicators

Uses the sales-to-purchase quantity ratio to identify vendor groups where sales quantities are lower than purchase quantities in the summarized data. These records can be prioritized for closer inventory review.

### 6. Estimated unsold inventory

Calculates an estimated value for the difference between purchased and sold quantities using purchase price, then aggregates the estimate by vendor to identify the largest contributors.

## Key numerical insights

The executed analysis produced the following quantified findings. These figures make the business implications of the analysis more concrete; they should be read alongside the data-validation note below.

| # | Finding | Numerical result | Business interpretation |
|---:|---|---:|---|
| 1 | Leading vendor by sales | **Diageo North America: $67.99M** | Diageo recorded the highest vendor sales in the executed output, followed by Martignetti Companies at **$39.33M** and Pernod Ricard USA at **$32.06M**. The gap highlights the importance of understanding the sales contribution of major suppliers. |
| 2 | Leading brands by sales | **Jack Daniel's No. 7 Black: $7.96M** | Tito's Handmade Vodka (**$7.40M**) and Grey Goose Vodka (**$7.21M**) were the next two leading brands. These products are useful reference points when reviewing product-level sales contribution. |
| 3 | Supplier concentration | **Top 10 vendors: 65.69% of purchases** | Almost two-thirds of purchase value was attributed to the ten largest vendors in the current output. Supplier dependency, alternative sourcing and vendor terms therefore merit review. |
| 4 | Unit price across purchase-size groups | **$39.07 small; $15.49 medium; $10.78 large** | The average observed unit price decreased across the small, medium and large purchase groups. This pattern is consistent with potential bulk-purchase savings, but should be tested on comparable products and after considering storage and holding costs. |
| 5 | Estimated unsold inventory value | **Approximately $2.71M** | The purchase-minus-sales estimate indicates a potentially material amount of capital tied up in unsold quantities. It is a screening estimate—not a verified closing-stock valuation—and should be reconciled against inventory records. |
| 6 | Vendors with the largest estimated unsold value | **Diageo: $722.21K; Jim Beam: $554.67K; Pernod Ricard: $470.63K** | These vendors were the largest contributors to the notebook's unsold-inventory estimate. They are sensible starting points for a more detailed stock and purchasing review. |
| 7 | Profit-margin comparison by sales group | **30.67% higher-sales rows; 39.71% lower-sales rows** | The lower-sales group had a higher average row-level margin in this analysis. This does not mean it generated more total profit; sales volume, total margin dollars and the grouping method should also be considered. |

### Interpretation and validation note

These values are taken from the executed project analysis and are not independently re-estimated in this README. In particular, the project report identifies a data-quality issue in the purchase-price join: it uses `Brand` alone where the documented matching key is `VendorNumber` plus `Brand`. That can duplicate or misattribute purchase records and affect downstream purchase, gross-profit, margin and inventory estimates. Correct the join and rerun the analysis before presenting affected figures as final business results. The estimated unsold value also uses a purchases-minus-sales proxy and does not, by itself, account for opening stock, returns, transfers, shrinkage or timing differences.

## Statistical analysis

The main analysis notebook also explores relationships and differences across numerical business measures through:

- Descriptive statistics using `DataFrame.describe()`.
- Histograms and boxplots for distribution and outlier exploration.
- Pearson correlation analysis and a correlation heatmap.
- 95% confidence-interval estimation for selected profit-margin groups.
- Welch's two-sample t-test to compare selected higher- and lower-sales groups.

## Power BI dashboard

The Power BI dashboard brings the analysis into a single business-facing view. It includes:

- KPI cards for total sales, gross profit, total purchases, profit margin and estimated unsold capital.
- Vendor purchase-contribution visualization.
- Top vendors by sales.
- Top brands by sales.
- Vendor-level sales and estimated unsold-inventory comparison.

The analysis notebook exports four prepared datasets for Power BI:

- `BrandPerformance.csv`
- `LowTurnoverVendor.csv`
- `VendorPerformance.csv`
- `vendor_sales_summary.csv`

## Repository structure

The following structure is recommended for the GitHub repository. The notebook and script names can be simplified to the names shown below when organizing the uploaded files.

```text
vendor-performance-analysis/
│
├── data/                              # Source CSV files (not committed)
├── notebooks/
│   ├── 01_database_exploration.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── 03_vendor_performance_analysis.ipynb
│
├── scripts/
│   └── ingestion_db.py                # CSV-to-SQLite ingestion script
│
├── power_bi_data/
│   ├── BrandPerformance.csv
│   ├── LowTurnoverVendor.csv
│   ├── VendorPerformance.csv
│   └── vendor_sales_summary.csv
│
├── dashboard/
│   └── Vendor_Performance_Dashboard.pbix  # Add the PBIX file if sharing it
│
├── report/
│   └── Vendor_Performance_Analysis_Report.pdf
│
├── vendor_readme_assets/
│   └── dashboard.png
│
├── logs/                              # Ingestion logs
├── requirements.txt
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone <https://github.com/parthgupta5555/vendor-performance-inventory-analysis>
cd vendor-performance-analysis
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install pandas numpy sqlalchemy matplotlib seaborn scipy jupyter
```

### 4. Add the source data

Create a `data/` directory in the repository root and place the six source CSV files there. Create a `logs/` directory for the ingestion log output.

### 5. Run the ingestion script

```bash
python scripts/ingestion_db.py
```

This creates the SQLite database file `inventory.db` and loads the source CSV files into tables.

### 6. Run the notebooks in order

```bash
jupyter notebook
```

Recommended execution order:

1. `01_database_exploration.ipynb` — inspect the database and ingestion workflow.
2. `02_exploratory_data_analysis.ipynb` — explore source tables and build the vendor–brand summary table.
3. `03_vendor_performance_analysis.ipynb` — perform EDA, business analysis and statistical analysis, then export the Power BI datasets.

### 7. Open the Power BI report

Load the exported CSV files from `power_bi_data/` into Power BI and open the dashboard project if the `.pbix` file is included in the repository.

## Project deliverables

- Reusable Python ingestion script.
- SQLite database workflow and SQL-based analytical table creation.
- Three Jupyter notebooks covering database exploration, EDA and business analysis.
- Four exported datasets prepared for Power BI.
- Power BI vendor-performance dashboard.
- Business analysis report with findings and recommendations.

## Business recommendations explored

The analysis translates the observed patterns into several areas for business action:

- Monitor supplier contribution and evaluate vendor dependency.
- Review low-sales, high-margin brands for possible pricing, promotion and distribution opportunities.
- Evaluate bulk purchasing opportunities alongside storage, cash-flow and inventory considerations.
- Investigate products and vendors with lower sales-to-purchase quantity ratios.
- Use vendor-level inventory estimates to prioritize stock reviews.
- Bring purchasing, sales, freight and profitability measures together when evaluating vendor performance.

## Author

**Parth Gupta**  
Data Analytics | Python | SQL | Power BI

---

*This project was developed as a practical business analytics exercise using transactional sales, purchasing and inventory data.*
