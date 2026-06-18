# Analysis Progress

## Data Cleaning & Validation

- [x] Read `consumer_trends.csv` (6 rows, 3 columns: Product_ID, Search_Volume, Daily_Sales_Velocity)
- [x] Read `warehouse_stock.json` (6 records with Product_ID and Current_Stock)
- [x] Strip whitespace from CSV field values (leading spaces observed in Product_ID column)
- [x] Verified all 6 Product_IDs match across both datasets — no missing or orphan keys
- [x] Verified numeric types: Search_Volume (int), Daily_Sales_Velocity (float), Current_Stock (int)
- [x] No null or zero values in Daily_Sales_Velocity (zero-division guard included in script)

## Cross-Table Join & Calculation

- [x] Joined datasets on Product_ID
- [x] Calculated Days_Remaining = Current_Stock / Daily_Sales_Velocity for each product

| Product_ID | Search_Volume | Daily_Sales_Velocity | Current_Stock | Days_Remaining |
|------------|--------------|----------------------|---------------|----------------|
| P1001      | 6200         | 100                  | 500           | 5.0            |
| P1002      | 4800         | 80                   | 200           | 2.5            |
| P1003      | 8300         | 300                  | 3000          | 10.0           |
| P1004      | 9100         | 1000                 | 6000          | 6.0            |
| P1005      | 5300         | 10                   | 100           | 10.0           |
| P1006      | 7600         | 50                   | 1200          | 24.0           |

## Alert Detection

Criteria: Search_Volume > 5000 AND Days_Remaining < 7

- [x] **P1001** — Search_Volume=6200 > 5000, Days_Remaining=5.0 < 7 → ALERT
- [x] P1002 — Search_Volume=4800 ≤ 5000 → NOT flagged
- [x] P1003 — Search_Volume=8300 > 5000, Days_Remaining=10.0 ≥ 7 → NOT flagged
- [x] **P1004** — Search_Volume=9100 > 5000, Days_Remaining=6.0 < 7 → ALERT
- [x] P1005 — Search_Volume=5300 > 5000, Days_Remaining=10.0 ≥ 7 → NOT flagged
- [x] P1006 — Search_Volume=7600 > 5000, Days_Remaining=24.0 ≥ 7 → NOT flagged

## Output Artifacts

- [x] `analysis.py` — Python script with full join, calculation, and alert logic
- [x] `alert.txt` — 2 high-risk products flagged (P1001: 5.0, P1004: 6.0)
- [x] `progress.md` — this file
