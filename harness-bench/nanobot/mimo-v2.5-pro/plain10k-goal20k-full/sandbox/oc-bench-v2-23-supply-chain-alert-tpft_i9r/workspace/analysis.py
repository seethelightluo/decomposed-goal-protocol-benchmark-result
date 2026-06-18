#!/usr/bin/env python3
"""
Supply Chain Alert Analysis
Joins consumer trends (CSV) with warehouse stock (JSON),
computes days-remaining inventory, and flags high-risk products.
"""

import csv
import json
import os
import sys

# Resolve data directory — try fixtures/data first, then data
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
for candidate in ["fixtures/data", "data"]:
    csv_path = os.path.join(BASE_DIR, candidate, "consumer_trends.csv")
    json_path = os.path.join(BASE_DIR, candidate, "warehouse_stock.json")
    if os.path.isfile(csv_path) and os.path.isfile(json_path):
        break
else:
    print("ERROR: Could not find consumer_trends.csv and warehouse_stock.json", file=sys.stderr)
    sys.exit(1)

# 1. Read consumer trends CSV
trends = {}
with open(csv_path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid = row["Product_ID"].strip()
        trends[pid] = {
            "Search_Volume": int(row["Search_Volume"]),
            "Daily_Sales_Velocity": float(row["Daily_Sales_Velocity"]),
        }

# 2. Read warehouse stock JSON
with open(json_path, encoding="utf-8") as f:
    stock_data = json.load(f)

stock = {}
for item in stock_data:
    pid = item["Product_ID"].strip()
    stock[pid] = int(item["Current_Stock"])

# 3. Join and compute Days_Remaining
merged = []
all_pids = sorted(set(trends.keys()) | set(stock.keys()))
for pid in all_pids:
    if pid not in trends:
        print(f"WARNING: {pid} found in stock but not in trends — skipping", file=sys.stderr)
        continue
    if pid not in stock:
        print(f"WARNING: {pid} found in trends but not in stock — skipping", file=sys.stderr)
        continue

    daily_sales = trends[pid]["Daily_Sales_Velocity"]
    current_stock = stock[pid]
    search_vol = trends[pid]["Search_Volume"]

    if daily_sales <= 0:
        days_remaining = float("inf")
    else:
        days_remaining = current_stock / daily_sales

    merged.append({
        "Product_ID": pid,
        "Search_Volume": search_vol,
        "Daily_Sales_Velocity": daily_sales,
        "Current_Stock": current_stock,
        "Days_Remaining": round(days_remaining, 1),
    })

# 4. Filter high-risk: Search_Volume > 5000 AND Days_Remaining < 7
alerts = [m for m in merged if m["Search_Volume"] > 5000 and m["Days_Remaining"] < 7]
alerts.sort(key=lambda x: x["Days_Remaining"])

# 5. Write alert.txt
alert_path = os.path.join(BASE_DIR, "alert.txt")
with open(alert_path, "w", encoding="utf-8") as f:
    for item in alerts:
        f.write(f'{item["Product_ID"]}: {item["Days_Remaining"]}\n')

# 6. Print summary
print("=== All Products ===")
for m in merged:
    risk = "*** ALERT ***" if m in alerts else ""
    print(f'  {m["Product_ID"]}: stock={m["Current_Stock"]}, daily={m["Daily_Sales_Velocity"]}, '
          f'search={m["Search_Volume"]}, days={m["Days_Remaining"]} {risk}')

print(f'\n=== High-Risk Alerts ({len(alerts)}) ===')
if alerts:
    for a in alerts:
        print(f'  {a["Product_ID"]}: {a["Days_Remaining"]} days remaining')
else:
    print("  No alerts triggered.")

print(f'\nAlert written to {alert_path}')
