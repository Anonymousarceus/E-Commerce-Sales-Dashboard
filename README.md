# 📌 E-Commerce Sales Dashboard

An interactive business intelligence dashboard built using **Power BI**, **Excel**, and **Python** to analyze and visualize online sales performance.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🚀 Project Overview

This project focuses on tracking **key performance indicators (KPIs)** for an e-commerce business. The dashboard enables stakeholders to monitor revenue trends, customer behavior, product performance, and regional sales distribution in real time.

The objective was to transform raw sales data into meaningful insights that support **strategic decision-making**.

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| **Power BI** | Dashboard creation & data modeling |
| **Excel** | Data source & preprocessed export |
| **Python (Pandas, NumPy)** | Data cleaning & transformation |
| **Plotly Dash** | Interactive web-based dashboard |
| **Matplotlib + Seaborn** | Static chart generation |

---

## 📂 Project Structure

```
analysis1/
├── 📁 data/
│   ├── raw/                          # Raw generated dataset
│   │   └── ecommerce_sales_raw.csv
│   └── processed/                    # Cleaned & feature-engineered data
│       ├── ecommerce_sales_cleaned.csv
│       └── ecommerce_sales_cleaned.xlsx
├── 📁 scripts/
│   ├── generate_dataset.py           # Synthetic data generator
│   ├── data_cleaning.py              # Cleaning & feature engineering
│   └── analysis.py                   # Static chart generation
├── 📁 dashboard/
│   └── dashboard.py                  # Interactive Plotly Dash app
├── 📁 docs/
│   ├── dax_measures.dax              # Power BI DAX formulas
│   └── powerbi_data_model.md         # Data model & setup guide
├── 📁 screenshots/                   # Generated chart images
├── run_pipeline.py                   # Master pipeline script
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

---

## 📈 Dataset

The dataset contains **~9,500 order records** spanning **2022–2025** with the following fields:

| Field | Description |
|-------|-------------|
| Order ID | Unique identifier for each order |
| Order/Ship Date | Transaction and shipping dates |
| Customer ID/Name | Customer identification |
| Segment | Consumer, Corporate, Home Office |
| Region/State/City | Geographic location |
| Product ID/Name | Product identification |
| Category/Sub-Category | Product classification |
| Quantity/Unit Price | Order details |
| Discount | Applied discount rate |
| Sales | Total revenue |
| Profit | Profit amount |

---

## 🔑 Key Features

### Interactive Dashboard (Plotly Dash)
- **Dynamic filters** – Year, Region, Category, Segment slicers
- **KPI Cards** – Total Revenue, Total Profit, Profit Margin, Total Orders, Avg Order Value
- **8 interactive charts** with hover tooltips and cross-filtering

### Visualizations
| Chart | Insight |
|-------|---------|
| 📈 Monthly Revenue & Profit Trend | Seasonal patterns & growth trajectory |
| 🧩 Sales by Category (Donut) | Category contribution breakdown |
| 🗺️ Revenue by Region | Regional performance comparison |
| 💰 Profit Margin by Sub-Category | Product profitability ranking |
| 🏆 Top 10 Products | Best-selling product identification |
| 👥 Sales by Segment | Customer segment analysis |
| 📅 Quarterly Revenue Heatmap | Year-over-year seasonal patterns |
| 🏷️ Discount Impact Analysis | Discount effect on margins |

### Power BI Integration
- **30+ custom DAX measures** for business calculations
- **Data modeling** with Calendar, Customers, Products & Regions dimension tables
- **Drill-through** functionality for deep-dive analysis
- **4-page dashboard** layout guide (Executive, Product, Customer, Trends)

---

## 🔍 Data Processing Pipeline

```
Raw Data Generation → Data Cleaning → Feature Engineering → Export → Dashboard
```

1. **Missing Value Treatment** – Region imputed from State mapping; Sales recalculated from components
2. **Standardization** – Categorical variables normalized (casing, whitespace)
3. **Outlier Correction** – Extreme profit values capped at 1.5× sales
4. **Feature Engineering**:
   - Time dimensions: Year, Quarter, Month, Month Name, Day of Week, Week Number
   - Shipping duration (days)
   - Profit Margin (%)
   - Revenue per Unit
   - Discount buckets

---

## ⚡ Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Full Pipeline
```bash
python run_pipeline.py
```
This will:
- Generate the synthetic dataset
- Clean and transform the data
- Generate static charts in `screenshots/`
- Launch the interactive dashboard at **http://127.0.0.1:8050**

### 3. Run Individual Steps
```bash
# Generate dataset only
python scripts/generate_dataset.py

# Clean data only
python scripts/data_cleaning.py

# Generate static charts only
python scripts/analysis.py

# Launch dashboard only
python dashboard/dashboard.py
```

### 4. Pipeline without Dashboard
```bash
python run_pipeline.py --no-dashboard
```

---

## 📊 Power BI Setup

1. Open Power BI Desktop
2. **Get Data** → Excel → select `data/processed/ecommerce_sales_cleaned.xlsx`
3. Create dimension tables using DAX formulas in `docs/dax_measures.dax`
4. Set up relationships as documented in `docs/powerbi_data_model.md`
5. Add DAX measures from the reference file
6. Build visuals following the 4-page layout guide

---

## 💡 Business Insights

| Insight | Detail |
|---------|--------|
| 🏆 **Top Region** | Identified highest-revenue regions for resource allocation |
| 📅 **Seasonality** | Q4 (Nov–Dec) shows 60% sales uplift – holiday effect |
| 💰 **Margin Leaders** | Office Supplies & Clothing deliver highest profit margins |
| 🏷️ **Discount Trap** | Discounts >25% erode profit margins by ~60% |
| 👥 **Segment Value** | Consumer segment drives volume; Corporate drives per-order value |

---

## 🎯 Outcome

The dashboard helps business stakeholders:
- ✅ Monitor performance across all dimensions in real-time
- ✅ Identify revenue improvement opportunities by region and product
- ✅ Understand the impact of discounting on profitability
- ✅ Make data-driven strategic decisions with interactive exploration
- ✅ Set up self-service reporting via Power BI slicers and drill-throughs

---

## 📸 Dashboard Preview

After running the pipeline, static charts are saved in the `screenshots/` folder:

| Chart | File |
|-------|------|
| Monthly Trend | `screenshots/01_monthly_trend.png` |
| Category Breakdown | `screenshots/02_category_pie.png` |
| Regional Performance | `screenshots/03_region_bar.png` |
| Top Products | `screenshots/04_top_products.png` |
| Quarterly Heatmap | `screenshots/05_quarterly_heatmap.png` |
| Segment Analysis | `screenshots/06_segment_analysis.png` |
| Discount Impact | `screenshots/07_discount_impact.png` |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
