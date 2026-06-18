import openpyxl
wb = openpyxl.load_workbook('/testbed/data/survey_responses.xlsx', data_only=True)
print('Sheets:', wb.sheetnames)
for name in wb.sheetnames:
    ws = wb[name]
    print('Sheet:', name, 'dims:', ws.dimensions, 'max_col:', ws.max_column, 'max_row:', ws.max_row)
    print('Headers:', [c.value for c in ws[1]])
