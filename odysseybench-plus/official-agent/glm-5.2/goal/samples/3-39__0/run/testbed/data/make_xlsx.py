from openpyxl import Workbook
class1 = [('Alice', 's1001'), ('Bob', 's1002'), ('Carol', 's1003'), ('Frank', 's1006'), ('Grace', 's1007'), ('Hank', 's1008'), ('Jack', 's1010')]
class2 = [('David', 's2004'), ('Eva', 's2005'), ('Ivy', 's2009')]
for path, students in [('/testbed/data/Class1/SID_Class_1.xlsx', class1), ('/testbed/data/Class2/SID_Class_2.xlsx', class2)]:
    wb = Workbook()
    ws = wb.active
    ws.append(['Name', 'ID'])
    for name, sid in students:
        ws.append([name, sid])
    wb.save(path)
    print('Wrote', path, 'with', len(students), 'students')
