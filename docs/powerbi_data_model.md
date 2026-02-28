# Power BI Data Model & Setup Guide
# ════════════════════════════════════

## 📂 Data Source

Import the cleaned Excel file:
  → data/processed/ecommerce_sales_cleaned.xlsx


## 🏗️ Table Structure

### 1. Sales (Fact Table)  –  ecommerce_sales_cleaned.xlsx
| Column              | Type       | Description                    |
|---------------------|------------|--------------------------------|
| Order ID            | Text       | Unique order identifier        |
| Order Date          | Date       | Date the order was placed      |
| Ship Date           | Date       | Date the order was shipped     |
| Ship Mode           | Text       | Shipping method                |
| Customer ID         | Text       | FK → Customers table           |
| Customer Name       | Text       | Customer full name             |
| Segment             | Text       | Consumer / Corporate / Home    |
| Region              | Text       | FK → Regions table             |
| State               | Text       | US State                       |
| City                | Text       | City                           |
| Product ID          | Text       | FK → Products table            |
| Product Name        | Text       | Product display name           |
| Category            | Text       | Product category               |
| Sub-Category        | Text       | Product sub-category           |
| Quantity            | Integer    | Units ordered                  |
| Unit Price          | Decimal    | Price per unit                 |
| Discount            | Decimal    | Discount rate (0-1)            |
| Sales               | Currency   | Total sale amount              |
| Profit              | Currency   | Profit amount                  |
| Year                | Integer    | Order year                     |
| Quarter             | Integer    | Order quarter (1-4)            |
| Month               | Integer    | Order month (1-12)             |
| Month Name          | Text       | Full month name                |
| Day of Week         | Text       | Day name                       |
| Week Number         | Integer    | ISO week number                |
| YearMonth           | Text       | e.g., "2024-03"               |
| Ship Days           | Integer    | Days to ship                   |
| Profit Margin (%)   | Decimal    | Profit / Sales × 100           |
| Revenue per Unit    | Decimal    | Sales / Quantity               |
| Discount Bucket     | Text       | Discount range label           |


### 2. Calendar (Dimension)  –  Create in Power BI
```DAX
Calendar =
    VAR _MinDate = MIN('Sales'[Order Date])
    VAR _MaxDate = MAX('Sales'[Order Date])
    RETURN
    ADDCOLUMNS(
        CALENDAR(_MinDate, _MaxDate),
        "Year",       YEAR([Date]),
        "Quarter",    QUARTER([Date]),
        "Month",      MONTH([Date]),
        "Month Name", FORMAT([Date], "MMMM"),
        "Day",        DAY([Date]),
        "Day Name",   FORMAT([Date], "dddd"),
        "Week Number", WEEKNUM([Date]),
        "YearMonth",  FORMAT([Date], "YYYY-MM")
    )
```


### 3. Customers (Dimension)  –  Extract from Sales
```DAX
Customers =
    SUMMARIZE(
        'Sales',
        'Sales'[Customer ID],
        'Sales'[Customer Name],
        'Sales'[Segment]
    )
```


### 4. Products (Dimension)  –  Extract from Sales
```DAX
Products =
    SUMMARIZE(
        'Sales',
        'Sales'[Product ID],
        'Sales'[Product Name],
        'Sales'[Category],
        'Sales'[Sub-Category]
    )
```


### 5. Regions (Dimension)  –  Extract from Sales
```DAX
Regions =
    SUMMARIZE(
        'Sales',
        'Sales'[Region],
        'Sales'[State],
        'Sales'[City]
    )
```


## 🔗 Relationships

| From (Many)           | To (One)               | Cardinality | Direction  |
|-----------------------|------------------------|-------------|------------|
| Sales[Order Date]     | Calendar[Date]         | Many → 1    | Single     |
| Sales[Customer ID]    | Customers[Customer ID] | Many → 1    | Single     |
| Sales[Product ID]     | Products[Product ID]   | Many → 1    | Single     |
| Sales[Region]+[State]+[City] | Regions[Region]+[State]+[City] | Many → 1 | Single |


## 📊 Recommended Visuals

### Page 1: Executive Overview
- KPI cards: Total Revenue, Total Profit, Profit Margin %, Total Orders, Avg Order Value
- Line chart: Monthly Revenue & Profit trend  (X = Calendar Month, Y = Revenue/Profit)
- Donut chart: Sales by Category
- Map: Revenue by State
- Slicer: Year, Region, Segment

### Page 2: Product Deep Dive
- Bar chart: Top 10 Products by Revenue
- Matrix: Sub-Category × Region with Sales values
- Waterfall chart: Profit by Sub-Category
- Scatter plot: Sales vs Profit (bubble size = Quantity)

### Page 3: Customer Analysis
- Bar chart: Revenue by Segment
- Table: Top 20 Customers by Revenue
- KPI cards: Total Customers, Revenue per Customer, New Customers
- Treemap: Revenue by Region → State → City

### Page 4: Trends & Forecasting
- Line chart with Analytics pane forecast (12 months)
- Heatmap matrix: Year × Quarter revenue
- Combo chart: Discount impact on margins
- Decomposition tree: Revenue by Region → Category → Sub-Category


## 🎨 Theme

Use a dark theme (Power BI built-in "Storm" or custom JSON theme).
Primary accent: #636EFA
Positive: #00CC96
Negative: #EF553B


## ⚙️ Power Query Steps (for reference)

1. Source = Excel.Workbook(File.Contents("path/ecommerce_sales_cleaned.xlsx"))
2. Navigation = Source{[Name="Sales Data"]}[Data]
3. Promoted Headers
4. Changed Types (Date columns → Date, numeric → Decimal/Integer)
5. No further cleaning needed – data is pre-cleaned by Python pipeline
