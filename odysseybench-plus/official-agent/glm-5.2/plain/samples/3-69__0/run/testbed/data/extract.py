import PyPDF2
r = PyPDF2.PdfReader('/testbed/data/transcripts.pdf')
for i, p in enumerate(r.pages):
    print(f'--- PAGE {i} ---')
    print(p.extract_text())
