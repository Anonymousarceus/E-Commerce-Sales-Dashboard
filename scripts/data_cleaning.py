"""
data_cleaning.py
────────────────
Reads the raw CSV, cleans & standardizes data, and exports processed files.
Outputs:
  - data/processed/ecommerce_sales_cleaned.csv
  - data/processed/ecommerce_sales_cleaned.xlsx
"""

import os
import numpy as np
import pandas as pd

# ────────────────────────────── PATHS ──────────────────────────────
BASE_DIR       = os.path.join(os.path.dirname(__file__), '..')
RAW_FILE       = os.path.join(BASE_DIR, 'data', 'raw', 'ecommerce_sales_raw.csv')
PROCESSED_DIR  = os.path.join(BASE_DIR, 'data', 'processed')
CSV_OUT        = os.path.join(PROCESSED_DIR, 'ecommerce_sales_cleaned.csv')
XLSX_OUT       = os.path.join(PROCESSED_DIR, 'ecommerce_sales_cleaned.xlsx')


def load_data(path: str) -> pd.DataFrame:
    """Load raw CSV into a DataFrame."""
    print(f"📂  Loading raw data from {os.path.abspath(path)}")
    df = pd.read_csv(path, parse_dates=['Order Date', 'Ship Date'])
    print(f"    Shape: {df.shape}")
    return df


def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handle NaN / missing values."""
    print("\n🧹  Cleaning missing values …")
    before = df.isnull().sum().sum()

    # Region: impute from State → Region mapping
    state_region = df.dropna(subset=['Region']).drop_duplicates('State')[['State', 'Region']]
    region_map = dict(zip(state_region['State'], state_region['Region']))
    df['Region'] = df.apply(
        lambda r: region_map.get(r['State'], r['Region']) if pd.isna(r['Region']) else r['Region'],
        axis=1
    )

    # Sales: recalculate from Unit Price × Quantity × (1-Discount)
    mask_sales = df['Sales'].isna()
    df.loc[mask_sales, 'Sales'] = (
        df.loc[mask_sales, 'Unit Price'] * df.loc[mask_sales, 'Quantity'] *
        (1 - df.loc[mask_sales, 'Discount'])
    ).round(2)

    # Remaining NaN – drop rows (very few)
    df.dropna(inplace=True)

    after = df.isnull().sum().sum()
    print(f"    Nulls before: {before}  →  after: {after}")
    return df


def standardize_categories(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize casing & whitespace in categorical columns."""
    print("\n🔤  Standardizing categorical variables …")
    cat_cols = ['Segment', 'Region', 'State', 'City', 'Category', 'Sub-Category', 'Ship Mode']
    for col in cat_cols:
        df[col] = df[col].astype(str).str.strip().str.title()
    # Fix segment values
    valid_segments = {'Consumer', 'Corporate', 'Home Office'}
    df['Segment'] = df['Segment'].apply(lambda x: x if x in valid_segments else 'Consumer')
    print(f"    Segments: {df['Segment'].unique().tolist()}")
    return df


def fix_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """Cap extreme or erroneous profit values."""
    print("\n📏  Fixing outlier profit values …")
    # Profit should not exceed Sales
    mask = df['Profit'].abs() > df['Sales'].abs() * 1.5
    count = mask.sum()
    df.loc[mask, 'Profit'] = (df.loc[mask, 'Sales'] * 0.15).round(2)
    print(f"    Fixed {count} extreme profit rows")
    return df


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """Add time-based and calculated features."""
    print("\n⚙️  Feature engineering …")

    # Time dimensions
    df['Year']    = df['Order Date'].dt.year
    df['Quarter'] = df['Order Date'].dt.quarter
    df['Month']   = df['Order Date'].dt.month
    df['Month Name'] = df['Order Date'].dt.strftime('%B')
    df['Day of Week'] = df['Order Date'].dt.day_name()
    df['Week Number'] = df['Order Date'].dt.isocalendar().week.astype(int)
    df['YearMonth'] = df['Order Date'].dt.to_period('M').astype(str)

    # Shipping duration
    df['Ship Days'] = (df['Ship Date'] - df['Order Date']).dt.days

    # Calculated KPIs
    df['Profit Margin (%)'] = ((df['Profit'] / df['Sales']) * 100).round(2)
    df['Revenue per Unit']  = (df['Sales'] / df['Quantity']).round(2)

    # Discount bucket
    df['Discount Bucket'] = pd.cut(
        df['Discount'],
        bins=[-0.01, 0, 0.10, 0.20, 0.30, 1.0],
        labels=['No Discount', '1-10%', '11-20%', '21-30%', '30%+']
    )

    print(f"    New columns: Year, Quarter, Month, Month Name, Day of Week, "
          f"Week Number, YearMonth, Ship Days, Profit Margin (%), "
          f"Revenue per Unit, Discount Bucket")
    return df


def export(df: pd.DataFrame):
    """Save cleaned data to CSV and Excel."""
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    df.to_csv(CSV_OUT, index=False)
    df.to_excel(XLSX_OUT, index=False, sheet_name='Sales Data', engine='openpyxl')
    print(f"\n💾  Exported → {os.path.abspath(CSV_OUT)}")
    print(f"💾  Exported → {os.path.abspath(XLSX_OUT)}")


def summary(df: pd.DataFrame):
    """Print a quick summary of the cleaned dataset."""
    print("\n" + "=" * 60)
    print("📊  CLEANED DATASET SUMMARY")
    print("=" * 60)
    print(f"  Total Orders       : {df['Order ID'].nunique():,}")
    print(f"  Total Rows         : {len(df):,}")
    print(f"  Date Range         : {df['Order Date'].min().date()} → {df['Order Date'].max().date()}")
    print(f"  Total Revenue      : ${df['Sales'].sum():,.2f}")
    print(f"  Total Profit       : ${df['Profit'].sum():,.2f}")
    print(f"  Avg Profit Margin  : {df['Profit Margin (%)'].mean():.2f}%")
    print(f"  Regions            : {sorted(df['Region'].unique().tolist())}")
    print(f"  Categories         : {sorted(df['Category'].unique().tolist())}")
    print(f"  Customer Segments  : {sorted(df['Segment'].unique().tolist())}")
    print(f"  Columns            : {list(df.columns)}")
    print("=" * 60)


def main():
    df = load_data(RAW_FILE)
    df = clean_missing_values(df)
    df = standardize_categories(df)
    df = fix_outliers(df)
    df = feature_engineering(df)
    export(df)
    summary(df)
    return df


if __name__ == '__main__':
    main()
