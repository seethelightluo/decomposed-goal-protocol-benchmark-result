import sys

pdf_path = '/testbed/data/car_inventory.pdf'

# Try fitz (PyMuPDF)
try:
    import fitz
    doc = fitz.open(pdf_path)
    print('FITZ_PAGES:', doc.page_count)
    full = []
    for i, page in enumerate(doc):
        t = page.get_text()
        full.append(t)
        print('=== PAGE', i, 'LEN', len(t), '===')
        print(t[:5000])
    text = '\n'.join(full)
    with open('/testbed/data/cars/extracted_text.txt', 'w') as f:
        f.write(text)
    print('FITZ_OK_LEN:', len(text))
    sys.exit(0)
except ImportError:
    print('NO_FITZ')
except Exception as e:
    print('FITZ_ERR:', e)

# Try pdfplumber
try:
    import pdfplumber
    full = []
    with pdfplumber.open(pdf_path) as pdf:
        print('PDFPLUMBER_PAGES:', len(pdf.pages))
        for i, page in enumerate(pdf.pages):
            t = page.extract_text() or ''
            full.append(t)
            print('=== PAGE', i, 'LEN', len(t), '===')
            print(t[:5000])
    text = '\n'.join(full)
    with open('/testbed/data/cars/extracted_text.txt', 'w') as f:
        f.write(text)
    print('PDFPLUMBER_OK_LEN:', len(text))
    sys.exit(0)
except ImportError:
    print('NO_PDFPLUMBER')
except Exception as e:
    print('PDFPLUMBER_ERR:', e)

# Try PyPDF2
try:
    import PyPDF2
    with open(pdf_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        print('PYPDF2_PAGES:', len(reader.pages))
        full = []
        for i, page in enumerate(reader.pages):
            t = page.extract_text() or ''
            full.append(t)
            print('=== PAGE', i, 'LEN', len(t), '===')
            print(t[:5000])
    text = '\n'.join(full)
    with open('/testbed/data/cars/extracted_text.txt', 'w') as f:
        f.write(text)
    print('PYPDF2_OK_LEN:', len(text))
    sys.exit(0)
except ImportError:
    print('NO_PYPDF2')
except Exception as e:
    print('PYPDF2_ERR:', e)

print('ALL_PDF_LIBS_FAILED')
