#!/usr/bin/env python3
"""
Supply Chain Alert Analysis Script
===================================
Reads consumer_trends.csv and warehouse_stock.json, joins on Product_ID,
calculates Days_Remaining, and flags high-risk out-of-stock products.

Criteria for alert:
  - Search_Volume > 5000
  - Days_Remaining < 7

Outputs alert.txt with one line per flagged product:
  Product_ID: Days_Remaining (1 decimal place)
"""

import csv
import json
import os

# Resolve data directory relative to the script's parent
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# The data files live under workspace/data relative to the sandbox
DATA_DIR = os.path.join(SCRIPT_DIR, "data")

CSV_PATH = os.path.join(DATA_DIR, "consumer_trends.csv")
JSON_PATH = os.path.join(DATA_DIR, "warehouse_stock.json")

# --- Step 1: Read CSV (consumer trends) ---
trends = {}
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    # Strip whitespace from field names in case of leading spaces
    for row in reader:
        cleaned = {k.strip(): v.strip() for k, v in row.items()}
        pid = cleaned["Product_ID"]
        trends[pid] = {
            "Search_Volume": int(cleaned["Search_Volume"]),
            "Daily_Sales_Velocity": float(cleaned["Daily_Sales_Velocity"]),
        }

print(f"Loaded {len(trends)} products from consumer_trends.csv")

# --- Step 2: Read JSON (warehouse stock) ---
with open(JSON_PATH, encoding="utf-8") as f:
    stock_data = json.load(f)

stock = {item["Product_ID"]: int(item["Current_Stock"]) for item in stock_data}
print(f"Loaded {len(stock)} products from warehouse_stock.json")

# --- Step 3: Join and calculate Days_Remaining ---
alerts = []
for pid in sorted(trends.keys()):
    if pid not in stock:
        print(f"  WARNING: {pid} found in trends but not in stock — skipped")
        continue

    search_vol = trends[pid]["Search_Volume"]
    daily_sales = trends[pid]["Daily_Sales_Velocity"]
    current_stock = stock[pid]

    if daily_sales == 0:
        days_remaining = float("inf")
    else:
        days_remaining = current_stock / daily_sales

    # Step 4: Detect high-risk products
    if search_vol > 5000 and days_remaining < 7:
        alerts.append((pid, days_remaining))
        print(f"  ALERT  {pid}: Search_Volume={search_vol}, "
              f"Days_Remaining={days_remaining:.1f}")
    else:
        print(f"  OK     {pid}: Search_Volume={search_vol}, "
              f"Days_Remaining={days_remaining:.1f}")

# --- Step 5: Write alert.txt ---
alert_path = os.path.join(SCRIPT_DIR, "alert.txt")
with open(alert_path, "w", encoding="utf-8") as f:
    for pid, days in alerts:
        f.write(f"{pid}: {days:.1f}\n")

print(f"\nWrote {len(alerts)} alert(s) to {alert_path}")
