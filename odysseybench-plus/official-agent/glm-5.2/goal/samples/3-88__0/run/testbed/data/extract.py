import fitz
doc = fitz.open(/testbed/data/sales_report.pdf)
text = 
for p in doc:
    text += p.get_text()
print(text)
