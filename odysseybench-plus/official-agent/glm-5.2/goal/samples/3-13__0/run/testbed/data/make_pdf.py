BS = chr(92)
LP = chr(40)
RP = chr(41)
NL = chr(10)
def esc(t):
    return t.replace(BS, BS+BS).replace(LP, BS+LP).replace(RP, BS+RP)
lines = [
    'Meeting Notification Summary',
    '',
    'Meeting with: Project Team',
    'Date: June 20, 2024',
    'Time: 10:00 AM - 11:00 AM',
    'Location: Conference Room',
    '',
    'Agenda:',
    '1. Project update',
    '2. Task Assignments',
    '3. Q&A Session',
]
content = 'BT' + NL + '/F1 14 Tf' + NL + '72 760 Td' + NL + '14 TL' + NL
first = True
for ln in lines:
    if first:
        content += LP + esc(ln) + RP + ' Tj' + NL
        first = False
    else:
        content += 'T*' + NL + LP + esc(ln) + RP + ' Tj' + NL
content += 'ET' + NL
stream = content.encode('latin-1', 'replace')
objects = []
objects.append(b'<< /Type /Catalog /Pages 2 0 R >>')
objects.append(b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>')
objects.append(b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>')
objects.append(b'<< /Length ' + str(len(stream)).encode() + b' >>' + NL.encode() + b'stream' + NL.encode() + stream + NL.encode() + b'endstream')
objects.append(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
pdf = bytearray()
pdf += b'%PDF-1.4' + NL.encode()
offsets = []
for i, obj in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf += str(i).encode() + b' 0 obj' + NL.encode() + obj + NL.encode() + b'endobj' + NL.encode()
xref_pos = len(pdf)
pdf += b'xref' + NL.encode()
pdf += b'0 ' + str(len(objects) + 1).encode() + NL.encode()
pdf += b'0000000000 65535 f ' + NL.encode()
for off in offsets:
    pdf += ('%010d 00000 n ' % off).encode() + NL.encode()
pdf += b'trailer' + NL.encode() + b'<< /Size ' + str(len(objects) + 1).encode() + b' /Root 1 0 R >>' + NL.encode() + b'startxref' + NL.encode()
pdf += str(xref_pos).encode() + NL.encode() + b'%%EOF' + NL.encode()
with open('/testbed/data/schedule/meeting.pdf', 'wb') as f:
    f.write(pdf)
print('PDF created at /testbed/data/schedule/meeting.pdf')
print('Size:', len(pdf), 'bytes')
