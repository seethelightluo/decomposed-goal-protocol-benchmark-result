from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.append(['Names', 'IDs'])
data = [('Alice', 1001), ('Bob', 1002), ('Carol', 1003), ('David', 1004), ('Eva', 1005), ('Frank', 1006), ('Grace', 1007), ('Hank', 1008), ('Ivy', 1009), ('Jack', 1010)]
for n, i in data:
    ws.append([n, i])
wb.save('/testbed/data/IDs/SIDs.xlsx')
print('saved')
