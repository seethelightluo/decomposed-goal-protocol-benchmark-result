from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = 'Students'
ws.append(['Name', 'ID'])
ws.append(['Alice', 51001])
ws.append(['Bob', 51002])
ws.append(['Carol', 51003])
wb.save('/testbed/data/SIDs.xlsx')
print('saved SIDs.xlsx')
