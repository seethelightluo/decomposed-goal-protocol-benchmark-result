import openpyxl
import os

students = [('Alice','s1001'),('Bob','s1002'),('Carol','s1003'),('David','s2004'),('Eva','s2005'),('Frank','s1006'),('Grace','s1007'),('Hank','s1008'),('Ivy','s2009'),('Jack','s1010')]
class1 = [s for s in students if s[1].startswith('s1')]
class2 = [s for s in students if s[1].startswith('s2')]

os.makedirs('/testbed/data/Class1', exist_ok=True)
os.makedirs('/testbed/data/Class2', exist_ok=True)

for path, data in [('/testbed/data/Class1/SID_Class_1.xlsx', class1), ('/testbed/data/Class2/SID_Class_2.xlsx', class2)]:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['Name','ID'])
    for row in data:
        ws.append(list(row))
    wb.save(path)

print('Class1:', class1)
print('Class2:', class2)
