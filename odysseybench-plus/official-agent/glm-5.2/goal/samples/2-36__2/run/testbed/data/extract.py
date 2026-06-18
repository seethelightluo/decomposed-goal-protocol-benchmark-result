import fitz
doc = fitz.open('/testbed/data/sales_report.pdf')
print('Pages:', doc.page_count)
all_text = []
for i in range(doc.page_count):
    t = doc[i].get_text()
    all_text.append(t)
    print('=== PAGE', i+1, '===')
    print(t)
