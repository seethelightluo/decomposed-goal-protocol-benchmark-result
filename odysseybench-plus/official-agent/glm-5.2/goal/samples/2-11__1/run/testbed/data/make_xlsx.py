import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Sold Items'
ws.append(['Date', 'Transaction', 'Item', 'Amount'])
rows = [
    ('2024-01-05', 'Sold', 'Desk', 300),
    ('2024-01-12', 'Sold', 'Monitor', 400),
    ('2024-01-20', 'Sold', 'Tablet', 500),
    ('2024-01-30', 'Sold', 'Keyboard', 100),
]
for r in rows:
    ws.append(list(r))
wb.save('/testbed/data/company_trading.xlsx')
print('saved company_trading.xlsx')

# verify
wb2 = openpyxl.load_workbook('/testbed/data/company_trading.xlsx')
ws2 = wb2.active
for row in ws2.iter_rows(values_only=True):
    print(row)
