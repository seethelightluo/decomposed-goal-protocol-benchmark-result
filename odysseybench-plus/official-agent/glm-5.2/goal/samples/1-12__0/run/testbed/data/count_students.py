import openpyxl
wb = openpyxl.load_workbook('/testbed/data/CS161_Class_Roster.xlsx')
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]
total = len(data)
seniors = sum(1 for r in data if r[3] is not None and str(r[3]).strip().lower() == 'senior')
print('Total students:', total)
print('Seniors:', seniors)
