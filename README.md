# Vendor Performance Analysis - Retail Inventory &Sales
_Analyzing vendor efficiency and profitability to support strategic purchasing and inventory decisions using SQL, Python and Power BI._

---

## Table of Contents
- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#tools--technologies">Tools & Technologies</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#data-cleaning--preparation">Data Cleaning & Preparation</a>
- <a href="#elporatory-data-analysis-eda">Exploratory Data Analysis (EDA)</a>
- <a href="#research-questions--key-findings">Research Questions & Key Findings</a>
- <a href="#how-to-run-this-project">How To Run This Project</a>
- <a href="#final-recommendations">Final Recommendations</a>
- <a href="#author-contact">Author Contact</a>

---

<h2><a class="anchor" id="overview"></a>Overview</h2>

This project evaluates vendor performance and retail inventory dynamics to drive strategic insights for purchasing, pricing, and inventory optimization. A complete data pipeline was built using SQL and ETL, Python for analysis and hypothesis testing, and Power BI for visualization.

---

<h2><a class = "anchor" id="business-problem"></a>Business Problem</h2>

Effective inventory and sales management are critical in the retail sector. This project aims to:
- Identify underperforming brands needing pricing or promotional adjustments
- Determine vendor contribution to sales and profits 
- Analyze the cost-benefit of bulk purchasing
- Investigate inventory turnover inefficiencies
- Statistically validate differences in vendor profitability

--- 
<h2><a class = "anchor" id = "dataset" ></a>Dataset</h2>

- Multiple CSV files located in `/data/` folder (sales,vendor, inventory)
- Summary table created from ingested data and used for analysis stored in `/processed/`

---

<h2><a class = "anchor" id = "tools--technologies"></a>Tools and Technologies</h2>

- SQL (Common Table Expressions, Joins, Filtering)
- Python (Pandas, Matplotlib, Seaborn, Scipy, SQLAlchemy)
- Power BI (Interactive Visualizations)
- GitHub

---

<h2><a class = "anchor" id = "project-structure"></a>Project Structure</h2>

```
VENDOR_INVENTORY/
│
├── dashboard/ # Power BI or dashboard exports
│ └── Vendor_inventory_dashboard.pbix
│
├── logs/ # Log files generated during processing
│ ├── get_vendor_summary.log
│ └── ingestion_db.log
│
├── notebooks/ # Jupyter notebooks for EDA and analytics
│ └── Vendor Performance.ipynb
│
├── processed/ # Processed or cleaned datasets
│ └── vendor_sales_summary.csv
│
├── reports/ # Final reports and documentation
│ └── Exploratory Data Analysis Insights.docx
│
├── scripts/ # Python scripts for data ingestion and analysis
│ ├── get_vendor_summary.py
│ └── ingestion_db.py
│
├── .gitignore # Git ignore rules
├── README.md # Project documentation
└── requirements.txt # Python dependencies

```
---

<h2><a class = "anchor" id= "data_cleaning--preparations"></a>Data Cleaning & Preparation</h2>
- Removed transactions with:
    - Gross Profit ≤ 0
    - Profit Margin ≤ 0
    - Sales Quantity = 0
- Created summary tables with vendor-level metrics
- COnverted data types, handled outliers, merged lookup tables

---

<h2><a class = "anchor" id = "exploratory-data-analysis-eda"></a>Exploratory Data Analysis (EDA)</h2>

**Negative or Zero Values Detected:**
- Gross Profit: Min -52,002.78 (loss-making sales) 
- Profit Margin: Min -∞ (sales at zero or below cost)
- Unsold Inventory: Indicating slow-moving stock

**Out;iers Identified:**
- High between Purchase Price & Profit
- Large Purchase/Actual Prices

**Correlation Analysis:**
- Weak between Purchase Price & profit
- Strong between Purchase Qty & Sales Qty (0.999)
- Negative between Profit Margin & Sales Price (-0.179)

---

<h2><a class = "anchor" id = "research-questions--key-findings"></a>Research Questions & Key Findings</h2>

1. **Brands for Promotions**: 198 brands with low sales but high profit margins
2. **Top Vendors**: Top 10 vendors = 65.69% pf purchase → risk of over-reliance
3. **Bulk Purchasing Impact**: 72% cost savings per unit in large orders
4. **Inventory Turnover**: $2.7M worth of unsold inventory
5. **Vendor Profitability**: 
    - High Vendors: Mean Margin = 31.17%
    - Low Vendors: Mean Margin = 41.55%
6. **Hypothesis Testing**: Statistically significant differences in profit margins → distinct vendor strategies

---
<h2><a class = "anchor" id = "how-to-run-this-project"></a>How to Run This Project</h2>

1. Clone the repository:
```bash
git clone https://github.com/HarshitJain0226/Vendor-inventory-Analytics.git
```
2. Load the CSVs  and ingest into database:
```bash
python scripts/ingestion_db.py
```
3. Create vendor summary table:
```bash
python scripts/get_vendor_summary.py
```
4. Open and run notebooks:
    - `notebooks/vendor_performance.ipynb`
5. Open Power BI Dashboard:
    - `dashboard/vendor_inventory_summary.pbix`

---
<h2><a class="anchor" id ="final-recommendations"></a>Final Recommendations</h2>

- Diversify vendor base to reduce risk
- Optimize bulk order strategies
- Reprice slow-moving, high-margin brands
- Clear unsold inventory strategically
- Impose marketing for underperforming vendors

---
<h2><a class = "anchor" id = "author--contact"></a>Author & Contact</h2>

**Harshit Jain**
Computer Science Undergrad and Aspiring Data Analyst
Email: harshitjain21.dev@gmail.com
[Linkedin](https://www.linkedin.com/in/harshit-jain-72b101237/)