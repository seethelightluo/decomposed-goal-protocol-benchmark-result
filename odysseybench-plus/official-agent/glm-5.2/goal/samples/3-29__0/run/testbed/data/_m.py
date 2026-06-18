import openpyxl

contacts = [
    {"Name": "Bob", "Phone": "+1 (555) 123-4567", "Email": "Bob@example.com", "Address": "1234 Elm Street, Anytown, USA"},
    {"Name": "John Doe", "Phone": "(123) 456-7890", "Email": "john.doe@example.com", "Address": "1234 Elm Street, Anytown, USA"},
]
contacts.sort(key=lambda x: x["Name"].lower())

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Contacts"
headers = ["Name", "Phone", "Email", "Address"]
ws.append(headers)
for c in contacts:
    ws.append([c[h] for h in headers])

wb.save("contact.xlsx")
print("Saved contact.xlsx")

wb2 = openpyxl.load_workbook("contact.xlsx")
for row in wb2.active.iter_rows(values_only=True):
    print(row)
