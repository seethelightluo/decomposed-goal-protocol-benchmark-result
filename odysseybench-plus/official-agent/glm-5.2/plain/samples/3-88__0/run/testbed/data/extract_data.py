import PyPDF2

with open('/testbed/data/sales_report.pdf', 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    print('Pages:', len(reader.pages))
    for i, page in enumerate(reader.pages):
        print(f'--- Page {i+1} ---')
        print(page.extract_text())
