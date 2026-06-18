import PyPDF2
r = PyPDF2.PdfReader('/testbed/data/sales_report.pdf')
for p in r.pages:
    print(p.extract_text())
