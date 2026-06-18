import sys

lines = [
    'Electric Failure',
    '',
    'Power outage detected, Our team is working on resolving the issue'
]

out_path = '/testbed/data/power_failure.pdf'

try:
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Arial', size=16)
    pdf.cell(0, 10, 'Electric Failure', ln=1)
    pdf.set_font('Arial', size=12)
    pdf.multi_cell(0, 8, 'Power outage detected, Our team is working on resolving the issue')
    pdf.output(out_path)
    print('PDF created with fpdf')
    sys.exit(0)
except Exception as e:
    print('fpdf failed:', e, file=sys.stderr)

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(out_path, pagesize=letter)
    c.drawString(72, 720, 'Electric Failure')
    c.drawString(72, 690, 'Power outage detected, Our team is working on resolving the issue')
    c.save()
    print('PDF created with reportlab')
    sys.exit(0)
except Exception as e:
    print('reportlab failed:', e, file=sys.stderr)

print('No PDF library available', file=sys.stderr)
sys.exit(1)
