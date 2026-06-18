from openpyxl import Workbook
import os

rows = [
    ['Date', 'Transaction', 'Item', 'Amount'],
    ['2024-01-01', 'Bought', 'Laptop', '$1500'],
    ['2024-01-05', 'Sold', 'Desk', '$300'],
    ['2024-01-10', 'Bought', 'Chair', '$200'],
    ['2024-01-12', 'Sold', 'Monitor', '$400'],
    ['2024-01-15', 'Bought', 'Printer', '$250'],
    ['2024-01-20', 'Sold', 'Tablet', '$500'],
    ['2024-01-25', 'Bought', 'Phone', '$600'],
    ['2024-01-30', 'Sold', 'Keyboard', '$100'],
]

wb = Workbook()
ws = wb.active
ws.title = 'Company Trading'
for r in rows:
    ws.append(r)

out = '/testbed/data/company_trading.xlsx'
wb.save(out)
print('saved', out, 'size', os.path.getsize(out))
