import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

# --- STORES ---
regions = ['East', 'West', 'South', 'Midwest']
states  = ['VA', 'NC', 'TX', 'OH', 'FL']
types   = ['Urban', 'Suburban', 'Rural']

stores = pd.DataFrame({
    'store_id':   range(1, 51),
    'store_name': [f'Store_{i}' for i in range(1, 51)],
    'region':     [random.choice(regions) for _ in range(50)],
    'state':      [random.choice(states)  for _ in range(50)],
    'store_type': [random.choice(types)   for _ in range(50)]
})

# --- PRODUCTS ---
categories = ['Household', 'Food', 'Seasonal', 'Health']
products = pd.DataFrame({
    'product_id':   range(1, 201),
    'product_name': [f'Product_{i}' for i in range(1, 201)],
    'category':     [random.choice(categories) for _ in range(200)],
    'unit_cost':    np.round(np.random.uniform(0.25, 3.0, 200), 2),
    'unit_price':   np.round(np.random.uniform(1.0,  5.0, 200), 2)
})

# --- SALES (full year 2024) ---
dates = pd.date_range('2024-01-01', '2024-12-31')
sales_rows = []
sale_id = 1
for date in dates:
    for store_id in random.sample(range(1, 51), 20):
        for product_id in random.sample(range(1, 201), 10):
            qty = random.randint(1, 50)
            disc = random.choice([0, 0, 0, 5, 10])
            sales_rows.append({
                'sale_id':       sale_id,
                'sale_date':     date.strftime('%Y-%m-%d'),
                'store_id':      store_id,
                'product_id':    product_id,
                'quantity_sold': qty,
                'discount_pct':  disc
            })
            sale_id += 1

sales = pd.DataFrame(sales_rows)

# --- INVENTORY ---
inventory_rows = []
for store_id in range(1, 51):
    for product_id in random.sample(range(1, 201), 30):
        restock = datetime(2024, 12, 31) - timedelta(days=random.randint(1, 60))
        inventory_rows.append({
            'store_id':            store_id,
            'product_id':          product_id,
            'stock_on_hand':       random.randint(0, 500),
            'shrinkage_units':     random.randint(0, 20),
            'last_restocked_date': restock.strftime('%Y-%m-%d')
        })

inventory = pd.DataFrame(inventory_rows)

# --- SAVE FILES ---
stores.to_csv('stores.csv',       index=False)
products.to_csv('products.csv',   index=False)
sales.to_csv('sales.csv',         index=False)
inventory.to_csv('inventory.csv', index=False)

print(f"✅ stores.csv     → {len(stores)} rows")
print(f"✅ products.csv   → {len(products)} rows")
print(f"✅ sales.csv      → {len(sales)} rows")
print(f"✅ inventory.csv  → {len(inventory)} rows")