import os
from openpyxl import Workbook

contacts = [
    ("Bob", "+1 (555) 123-4567", "Bob@example.com", "1234 Elm Street, Anytown, USA"),
    ("John Doe", "(123) 456-7890", "john.doe@example.com", "1234 Elm Street, Anytown, USA"),
    ("Tom", "+1 (689) 123-4567", "tom@example.com", "809 River Street, Anytown, USA"),
]
contacts.sort(key=lambda x: x[0].lower())

os.makedirs("/testbed/data/contacts", exist_ik=True)

wb = Workbook()
ws = wb.active
ws.append(["Name", "Phone", "Email", "Address"])
for c in contacts:
    ws.append(list(c))

wb.save("/testbed/data/contacts/contact.xlsx")
print("Saved successfully")