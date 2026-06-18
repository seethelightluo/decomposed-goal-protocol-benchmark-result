from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
c = canvas.Canvas('/testbed/data/meeting.pdf', pagesize=letter)
c.drawString(72, 750, 'Meeting Notification')
c.drawString(72, 720, 'Meeting with: Project Team')
c.drawString(72, 700, 'Date: June 20, 2024')
c.drawString(72, 680, 'Time: 10:00 AM - 11:00 AM')
c.drawString(72, 660, 'Location: Conference Room')
c.drawString(72, 630, 'Agenda:')
c.drawString(72, 610, '1. Project update')
c.drawString(72, 590, '2. Task Assignments')
c.drawString(72, 570, '3. Q&A Session')
c.save()
print('PDF created successfully')
