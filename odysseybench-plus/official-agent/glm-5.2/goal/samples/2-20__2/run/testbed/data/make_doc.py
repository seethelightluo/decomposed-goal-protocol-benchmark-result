import openpyxl
wb = openpyxl.load_workbook('/testbed/data/CS161_Class_Roster.xlsx')
ws = wb.active
matches = []
for r in ws.iter_rows(min_row=2):
    sid = r[0].value
    last = r[1].value
    first = r[2].value
    final = r[8].value
    if final is not None and str(final).strip() == '100':
        matches.append((sid, first, last))
print('COUNT=' + str(len(matches)))
for m in matches:
    print(m)
try:
    from docx import Document
    doc = Document()
    for sid, first, last in matches:
        doc.add_paragraph(str(sid) + ', ' + str(first) + ' ' + str(last))
    doc.save('/testbed/data/makeup_exam_list.docx')
    print('SAVED_DOCX')
except ImportError:
    print('DOCX_MISSING')
