import openpyxl
wb = openpyxl.load_workbook('/testbed/data/contact.xlsx')
ws = wb.active
for row in ws.iter_rows(values_only=True):
    print(row)
