"""
generate_dataset.py
───────────────────
Generates a realistic synthetic e-commerce sales dataset for the dashboard.
Outputs: data/raw/ecommerce_sales_raw.csv
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# ──────────────────────────────── CONFIG ────────────────────────────────
NUM_ORDERS = 9_500          # total order lines
START_DATE = datetime(2022, 1, 1)
END_DATE   = datetime(2025, 12, 31)
SEED       = 42
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'ecommerce_sales_raw.csv')

random.seed(SEED)
np.random.seed(SEED)


# ──────────────────────────── REFERENCE DATA ────────────────────────────
REGIONS = ['North', 'South', 'East', 'West']
STATES = {
    'North': ['New York', 'Pennsylvania', 'Massachusetts', 'Connecticut', 'New Jersey'],
    'South': ['Texas', 'Florida', 'Georgia', 'Virginia', 'North Carolina'],
    'East':  ['Ohio', 'Michigan', 'Illinois', 'Indiana', 'Wisconsin'],
    'West':  ['California', 'Washington', 'Oregon', 'Colorado', 'Arizona'],
}
CITIES = {
    'New York': ['New York City', 'Buffalo', 'Albany'],
    'Pennsylvania': ['Philadelphia', 'Pittsburgh'],
    'Massachusetts': ['Boston', 'Cambridge'],
    'Connecticut': ['Hartford', 'New Haven'],
    'New Jersey': ['Newark', 'Jersey City'],
    'Texas': ['Houston', 'Dallas', 'Austin', 'San Antonio'],
    'Florida': ['Miami', 'Orlando', 'Tampa'],
    'Georgia': ['Atlanta', 'Savannah'],
    'Virginia': ['Richmond', 'Virginia Beach'],
    'North Carolina': ['Charlotte', 'Raleigh'],
    'Ohio': ['Columbus', 'Cleveland', 'Cincinnati'],
    'Michigan': ['Detroit', 'Grand Rapids'],
    'Illinois': ['Chicago', 'Springfield'],
    'Indiana': ['Indianapolis', 'Fort Wayne'],
    'Wisconsin': ['Milwaukee', 'Madison'],
    'California': ['Los Angeles', 'San Francisco', 'San Diego', 'Sacramento'],
    'Washington': ['Seattle', 'Tacoma'],
    'Oregon': ['Portland', 'Eugene'],
    'Colorado': ['Denver', 'Colorado Springs'],
    'Arizona': ['Phoenix', 'Tucson'],
}

SEGMENTS = ['Consumer', 'Corporate', 'Home Office']
SHIP_MODES = ['Standard Class', 'Second Class', 'First Class', 'Same Day']

CATEGORIES = {
    'Technology': {
        'sub': ['Phones', 'Laptops', 'Tablets', 'Accessories', 'Monitors'],
        'price_range': (50, 1800),
        'margin_range': (0.10, 0.35),
    },
    'Furniture': {
        'sub': ['Chairs', 'Tables', 'Bookcases', 'Desks', 'Sofas'],
        'price_range': (30, 900),
        'margin_range': (0.05, 0.30),
    },
    'Office Supplies': {
        'sub': ['Paper', 'Binders', 'Pens', 'Storage', 'Envelopes'],
        'price_range': (2, 120),
        'margin_range': (0.15, 0.50),
    },
    'Clothing': {
        'sub': ['Men\'s Apparel', 'Women\'s Apparel', 'Footwear', 'Accessories'],
        'price_range': (10, 250),
        'margin_range': (0.20, 0.55),
    },
}

PRODUCTS = {}
for cat, info in CATEGORIES.items():
    for sub in info['sub']:
        for i in range(1, random.randint(3, 6)):
            pid = f"PROD-{len(PRODUCTS)+1:04d}"
            PRODUCTS[pid] = {
                'Product Name': f"{sub} – Model {chr(64+i)}",
                'Category': cat,
                'Sub-Category': sub,
                'price_range': info['price_range'],
                'margin_range': info['margin_range'],
            }

CUSTOMER_NAMES = [
    'Alice Johnson', 'Bob Smith', 'Charlie Davis', 'Diana Martinez',
    'Ethan Brown', 'Fiona Wilson', 'George Taylor', 'Hannah Anderson',
    'Ian Thomas', 'Julia Jackson', 'Kevin White', 'Laura Harris',
    'Michael Clark', 'Nancy Lewis', 'Oliver Robinson', 'Patricia Walker',
    'Quinn Young', 'Rachel King', 'Samuel Wright', 'Tina Lopez',
    'Uma Scott', 'Victor Green', 'Wendy Adams', 'Xavier Baker',
    'Yvonne Nelson', 'Zachary Hill', 'Amy Carter', 'Brian Mitchell',
    'Catherine Perez', 'David Roberts', 'Emily Turner', 'Frank Phillips',
    'Grace Campbell', 'Henry Parker', 'Isabella Evans', 'Jack Edwards',
    'Karen Collins', 'Liam Stewart', 'Mia Sanchez', 'Noah Morris',
]

CUSTOMERS = {}
for i, name in enumerate(CUSTOMER_NAMES, start=1):
    cid = f"CUST-{i:04d}"
    region = random.choice(REGIONS)
    state = random.choice(STATES[region])
    city = random.choice(CITIES[state])
    CUSTOMERS[cid] = {
        'Customer Name': name,
        'Segment': random.choice(SEGMENTS),
        'Region': region,
        'State': state,
        'City': city,
    }


# ──────────────────────────── GENERATE ORDERS ───────────────────────────
def seasonal_weight(date: datetime) -> float:
    """Returns multiplier for seasonal sales patterns (Q4 holiday boost)."""
    month = date.month
    if month in (11, 12):
        return 1.6
    if month in (1, 2):
        return 0.75
    if month in (6, 7, 8):
        return 1.15
    return 1.0


def random_date() -> datetime:
    """Weighted random date favouring recent years and seasonal peaks."""
    delta_days = (END_DATE - START_DATE).days
    while True:
        day_offset = int(np.random.beta(2, 1.5) * delta_days)
        d = START_DATE + timedelta(days=day_offset)
        if random.random() < seasonal_weight(d) / 1.6:
            return d


def generate_row(order_id: int) -> dict:
    cid = random.choice(list(CUSTOMERS.keys()))
    cust = CUSTOMERS[cid]
    pid = random.choice(list(PRODUCTS.keys()))
    prod = PRODUCTS[pid]

    order_date = random_date()
    ship_mode = random.choices(SHIP_MODES, weights=[0.5, 0.25, 0.15, 0.10])[0]
    ship_days = {'Standard Class': random.randint(4, 7),
                 'Second Class': random.randint(2, 4),
                 'First Class': random.randint(1, 2),
                 'Same Day': 0}[ship_mode]
    ship_date = order_date + timedelta(days=ship_days)

    quantity = random.choices(range(1, 11), weights=[30, 25, 15, 10, 7, 5, 3, 2, 2, 1])[0]
    unit_price = round(random.uniform(*prod['price_range']), 2)
    discount = random.choices([0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30],
                              weights=[40, 15, 15, 10, 10, 5, 5])[0]
    sales = round(unit_price * quantity * (1 - discount), 2)
    margin = random.uniform(*prod['margin_range'])
    if discount >= 0.25:
        margin *= 0.4           # heavy discount erodes profit
    profit = round(sales * margin, 2)

    # Introduce some realistic messiness for the cleaning script
    region_val = cust['Region']
    segment_val = cust['Segment']
    if random.random() < 0.03:                       # 3 % missing region
        region_val = np.nan
    if random.random() < 0.02:                       # 2 % casing issues
        segment_val = segment_val.upper()
    if random.random() < 0.015:                      # 1.5 % missing sales
        sales = np.nan
    if random.random() < 0.01:                       # 1 % negative profit typo
        profit = -abs(profit) * random.uniform(1.5, 3)

    return {
        'Order ID': f"ORD-{order_id:05d}",
        'Order Date': order_date.strftime('%Y-%m-%d'),
        'Ship Date': ship_date.strftime('%Y-%m-%d'),
        'Ship Mode': ship_mode,
        'Customer ID': cid,
        'Customer Name': cust['Customer Name'],
        'Segment': segment_val,
        'Region': region_val,
        'State': cust['State'],
        'City': cust['City'],
        'Product ID': pid,
        'Product Name': prod['Product Name'],
        'Category': prod['Category'],
        'Sub-Category': prod['Sub-Category'],
        'Quantity': quantity,
        'Unit Price': unit_price,
        'Discount': discount,
        'Sales': sales,
        'Profit': profit,
    }


def main():
    print("🔄  Generating synthetic e-commerce dataset …")
    rows = [generate_row(i) for i in range(1, NUM_ORDERS + 1)]
    df = pd.DataFrame(rows)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"✅  Dataset saved → {os.path.abspath(OUTPUT_FILE)}")
    print(f"    Rows : {len(df):,}")
    print(f"    Cols : {list(df.columns)}")
    print(f"    Date range : {df['Order Date'].min()} → {df['Order Date'].max()}")
    print(f"    Missing values:\n{df.isnull().sum()[df.isnull().sum()>0].to_string()}")


if __name__ == '__main__':
    main()
