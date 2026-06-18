# Build a minimal PDF manually (no external libraries required)
lines = [
    'From: gradescope@gmail.com',
    'To: Bob123@gmail.com',
    'Subject: Gradescope',
    'Sent at: 2024-01-02 03:00:00',
    '',
    'Your Project 2 has been graded.',
]

# Escape parentheses for PDF string safety
esc = []
for ln in lines:
    s = ln.replace('\', '\\').replace('(', '\(').replace(')', '\)')
    esc.append(s)

# Build content stream with text using built-in Helvetica font
text_cmds = ['BT', '/F1 12 Tf', '14 TL', '72 720 Td']
for i, s in enumerate(esc):
    if i == 0:
        text_cmds.append('(%s) Tj' % s)
    else:
        text_cmds.append('T* (%s) Tj' % s)
text_cmds.append('ET')
stream = '\n'.join(text_cmds)
stream_bytes = stream.encode('latin-1')

objects = []
objects.append(b'<< /Type /Catalog /Pages 2 0 R >>')
objects.append(b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>')
objects.append(
    b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] '
    b'/Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>'
)
objects.append(
    b'<< /Length ' + str(len(stream_bytes)).encode('latin-1') + b' >>\nstream\n'
    + stream_bytes + b'\nendstream'
)
objects.append(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')

pdf = bytearray()
pdf += b'%PDF-1.4\n'
offsets = []
for idx, obj in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf += ('%d 0 obj\n' % idx).encode('latin-1')
    pdf += obj
    pdf += b'\nendobj\n'

xref_pos = len(pdf)
pdf += b'xref\n'
pdf += ('0 %d\n' % (len(objects) + 1)).encode('latin-1')
pdf += b'0000000000 65535 f \n'
for off in offsets:
    pdf += ('%010d 00000 n \n' % off).encode('latin-1')
pdf += b'trailer\n'
pdf += ('<< /Size %d /Root 1 0 R >>\n' % (len(objects) + 1)).encode('latin-1')
pdf += b'startxref\n'
pdf += ('%d\n' % xref_pos).encode('latin-1')
pdf += b'%%EOF'

with open('/testbed/data/Jan_emails.pdf', 'wb') as f:
    f.write(pdf)

print('PDF written successfully')
print('Size:', len(pdf), 'bytes')
