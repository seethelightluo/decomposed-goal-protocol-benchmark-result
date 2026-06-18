import PyPDF2
r = PyPDF2.PdfReader('/testbed/data/sales_report.pdf')
print('Number of pages:', len(r.pages))
for i, p in enumerate(r.pages):
    print(f'--- PAGE {i+1} ---')
    print(p.extract_text())
