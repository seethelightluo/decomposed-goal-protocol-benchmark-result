import PyPDF2
pdf = PyPDF2.PdfReader('sales_report.pdf')
print('TOTAL PAGES:', len(pdf.pages))
for i, page in enumerate(pdf.pages):
    print(f'=== PAGE {i+1} ===')
    print(page.extract_text())
