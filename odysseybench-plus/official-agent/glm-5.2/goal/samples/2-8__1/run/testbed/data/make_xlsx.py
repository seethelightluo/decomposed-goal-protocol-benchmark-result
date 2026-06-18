import openpyxl

wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Contacts'
ws.append(['Name', 'Phone', 'Email', 'Address'])
ws.append(['Bob', '+1 (555) 123-4567', 'Bob@example.com', '1234 Elm Street, Anytown, USA'])
ws.append(['John Doe', '(123) 456-7890', 'john.doe@example.com', '1234 Elm Street, Anytown, USA'])
wb.save('/testbed/data/contact.xlsx')
print('saved')
