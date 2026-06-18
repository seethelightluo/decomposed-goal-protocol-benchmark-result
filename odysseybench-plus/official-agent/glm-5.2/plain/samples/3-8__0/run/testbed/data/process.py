import openpyxl
from openpyxl import Workbook

wb = openpyxl.load_workbook('/testbed/data/company_revenues.xlsx')
ws = wb.active

new_wb = Workbook()
new_ws = new_wb.active
new_ws.cell(row=1, column=1, value='Year')
new_ws.cell(row=1, column=2, value='Revenue ($)')

r = 2
for row in ws.iter_rows(min_row=2, values_only=True):
    year, revenue = row[0], row[1]
    if revenue is not None and revenue >= 3000000:
        new_ws.cell(row=r, column=1, value=year)
        new_ws.cell(row=r, column=2, value=revenue)
        r += 1

new_wb.save('/testbed/data/new.xlsx')
print('Saved new.xlsx with', r-2, 'rows')
