import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.title = Contacts
ws.append([Name, Phone, Email, Address])
ws.append([Bob, +4
