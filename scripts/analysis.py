"""
analysis.py
───────────
Standalone analysis script that generates static charts and a summary report.
Use this if you don't want to run the interactive Dash dashboard.
Outputs: screenshots/ folder with PNG charts.
"""

import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ──────────────────────────── CONFIG ────────────────────────────
BASE_DIR    = os.path.join(os.path.dirname(__file__), '..')
DATA_PATH   = os.path.join(BASE_DIR, 'data', 'processed', 'ecommerce_sales_cleaned.csv')
OUTPUT_DIR  = os.path.join(BASE_DIR, 'screenshots')

sns.set_theme(style='darkgrid', palette='Set2')
plt.rcParams.update({
    'figure.facecolor': '#1a1c23',
    'axes.facecolor':   '#1a1c23',
    'text.color':       '#e8e8e8',
    'axes.labelcolor':  '#e8e8e8',
    'xtick.color':      '#aaaaaa',
    'ytick.color':      '#aaaaaa',
    'figure.dpi':       150,
})

ACCENT   = '#636efa'
POSITIVE = '#00cc96'
NEGATIVE = '#ef553b'


def load():
    df = pd.read_csv(DATA_PATH, parse_dates=['Order Date', 'Ship Date'])
    print(f"Loaded {len(df):,} rows")
    return df


def save(fig, name):
    path = os.path.join(OUTPUT_DIR, name)
    fig.savefig(path, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  Saved → {path}")


def kpi_summary(df):
    print("\n" + "=" * 60)
    print("  KPI SUMMARY")
    print("=" * 60)
    print(f"  Total Revenue      : ${df['Sales'].sum():,.2f}")
    print(f"  Total Profit       : ${df['Profit'].sum():,.2f}")
    print(f"  Profit Margin      : {df['Profit'].sum() / df['Sales'].sum() * 100:.1f}%")
    print(f"  Total Orders       : {df['Order ID'].nunique():,}")
    print(f"  Avg Order Value    : ${df['Sales'].sum() / df['Order ID'].nunique():,.2f}")
    print(f"  Total Customers    : {df['Customer ID'].nunique():,}")
    print("=" * 60 + "\n")


def plot_monthly_trend(df):
    monthly = df.groupby('YearMonth').agg(Revenue=('Sales', 'sum'),
                                           Profit=('Profit', 'sum')).reset_index()
    monthly = monthly.sort_values('YearMonth')

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(monthly['YearMonth'], monthly['Revenue'], color=ACCENT, linewidth=1.5, label='Revenue')
    ax.fill_between(monthly['YearMonth'], monthly['Revenue'], alpha=0.15, color=ACCENT)
    ax.plot(monthly['YearMonth'], monthly['Profit'], color=POSITIVE, linewidth=1.5, label='Profit')
    ax.set_title('Monthly Revenue & Profit Trend', fontsize=14, fontweight='bold', pad=12)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    ax.legend(frameon=False)
    nth = max(len(monthly) // 12, 1)
    ax.set_xticks(ax.get_xticks()[::nth])
    plt.xticks(rotation=45)
    save(fig, '01_monthly_trend.png')


def plot_category_pie(df):
    cat = df.groupby('Category')['Sales'].sum()
    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        cat, labels=cat.index, autopct='%1.1f%%', startangle=90,
        colors=sns.color_palette('Set2', len(cat)),
        pctdistance=0.8, wedgeprops=dict(width=0.45))
    for t in texts + autotexts:
        t.set_color('#e8e8e8')
    ax.set_title('Sales by Category', fontsize=14, fontweight='bold', pad=16)
    save(fig, '02_category_pie.png')


def plot_region_bar(df):
    region = df.groupby('Region').agg(Revenue=('Sales', 'sum'),
                                       Profit=('Profit', 'sum')).reset_index()
    region = region.sort_values('Revenue')

    fig, ax = plt.subplots(figsize=(9, 5))
    y = range(len(region))
    ax.barh(y, region['Revenue'], color=ACCENT, label='Revenue', height=0.4, align='edge')
    ax.barh([i - 0.4 for i in y], region['Profit'], color=POSITIVE, label='Profit', height=0.4, align='edge')
    ax.set_yticks([i - 0.2 for i in y])
    ax.set_yticklabels(region['Region'])
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    ax.legend(frameon=False)
    ax.set_title('Revenue & Profit by Region', fontsize=14, fontweight='bold', pad=12)
    save(fig, '03_region_bar.png')


def plot_top_products(df):
    top = df.groupby('Product Name')['Sales'].sum().nlargest(10).sort_values()
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top.index, top.values, color=ACCENT)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    ax.set_title('Top 10 Products by Revenue', fontsize=14, fontweight='bold', pad=12)
    for i, v in enumerate(top.values):
        ax.text(v + top.max() * 0.01, i, f'${v:,.0f}', va='center', fontsize=9, color='#e8e8e8')
    save(fig, '04_top_products.png')


def plot_quarterly_heatmap(df):
    heat = df.groupby(['Year', 'Quarter'])['Sales'].sum().reset_index()
    pivot = heat.pivot(index='Year', columns='Quarter', values='Sales').fillna(0)
    pivot.columns = [f"Q{c}" for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=',.0f', cmap='Blues', linewidths=0.5,
                ax=ax, cbar_kws={'label': 'Revenue ($)'},
                annot_kws={'color': '#e8e8e8', 'fontsize': 10})
    ax.set_title('Quarterly Revenue Heatmap', fontsize=14, fontweight='bold', pad=12)
    ax.set_ylabel('')
    save(fig, '05_quarterly_heatmap.png')


def plot_segment_analysis(df):
    seg = df.groupby('Segment').agg(Revenue=('Sales', 'sum'),
                                     Profit=('Profit', 'sum'),
                                     Orders=('Order ID', 'nunique')).reset_index()

    fig, ax1 = plt.subplots(figsize=(8, 5))
    x = range(len(seg))
    ax1.bar(x, seg['Revenue'], color=ACCENT, width=0.5, label='Revenue')
    ax1.set_xticks(x)
    ax1.set_xticklabels(seg['Segment'])
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'${v:,.0f}'))
    ax1.set_ylabel('Revenue', color=ACCENT)

    ax2 = ax1.twinx()
    ax2.plot(x, seg['Orders'], color=POSITIVE, marker='o', linewidth=2, label='Orders')
    ax2.set_ylabel('Orders', color=POSITIVE)
    ax2.tick_params(axis='y', colors=POSITIVE)

    ax1.set_title('Sales & Orders by Segment', fontsize=14, fontweight='bold', pad=12)
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc='upper left')
    save(fig, '06_segment_analysis.png')


def plot_discount_impact(df):
    disc = df.groupby('Discount Bucket', observed=True).agg(
        Avg_Margin=('Profit Margin (%)', 'mean'),
        Total_Sales=('Sales', 'sum'),
    ).reset_index()

    fig, ax1 = plt.subplots(figsize=(8, 5))
    x = range(len(disc))
    ax1.bar(x, disc['Total_Sales'], color=ACCENT, width=0.5, label='Total Sales')
    ax1.set_xticks(x)
    ax1.set_xticklabels(disc['Discount Bucket'].astype(str), rotation=15)
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'${v:,.0f}'))
    ax1.set_ylabel('Total Sales')

    ax2 = ax1.twinx()
    ax2.plot(x, disc['Avg_Margin'], color=NEGATIVE, marker='o', linewidth=2, label='Avg Margin %')
    ax2.set_ylabel('Avg Profit Margin %', color=NEGATIVE)
    ax2.tick_params(axis='y', colors=NEGATIVE)

    ax1.set_title('Discount Impact on Sales & Margins', fontsize=14, fontweight='bold', pad=12)
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc='upper right')
    save(fig, '07_discount_impact.png')


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = load()
    kpi_summary(df)

    print("📊  Generating charts …")
    plot_monthly_trend(df)
    plot_category_pie(df)
    plot_region_bar(df)
    plot_top_products(df)
    plot_quarterly_heatmap(df)
    plot_segment_analysis(df)
    plot_discount_impact(df)
    print("\n✅  All charts saved to screenshots/ folder")


if __name__ == '__main__':
    main()
