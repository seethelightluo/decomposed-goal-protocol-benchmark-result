for lib in ['pdfplumber', 'PyPDF2', 'fitz', 'pdfminer']:
    try:
        __import__(lib)
        print(lib, 'available')
    except ImportError:
        print(lib, 'NOT available')
