import os
from openpyxl import Workbook

records = [
    ('Date', 'Transaction', 'Item', 'Amount'),
    ('2024-01-01', 'Bought', 'Laptop', '$1500'),
    ('2024-01-05', 'Sold', 'Desk', '$300'),
    ('2024-01-10', 'Bought', 'Chair', '$200'),
    ('2024-01-12', 'Sold', 'Monitor', '$400'),
    ('2024-01-15', 'Bought', 'Printer', '$250'),
    ('2024-01-20', 'Sold', 'Tablet', '$500'),
    ('2024-01-25', 'Bought', 'Phone', '$600'),
    ('2024-01-30', 'Sold', 'Keyboard', '$100'),
]

os.makedirs('trading', exist_ok=True)
wb = Workbook()
ws = wb.active
ws.title = 'Company Trading'
for row in records:
    ws.append(row)
wb.save('/testbed/data/trading/company_trading.xlsx')
print('Saved to /testbed/data/trading/company_trading.xlsx')
print('Rows:', ws.max_row, 'Cols:', ws.max_column)
