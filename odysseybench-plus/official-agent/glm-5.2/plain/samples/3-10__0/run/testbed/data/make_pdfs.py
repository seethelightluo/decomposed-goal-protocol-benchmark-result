from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

emails = {
    'Alice': [
        ('coupon', 'From: amazon@gmail.com\nTo: Alice@gmail.com\nSubject: black friday\nContent: here is a discount coupon for this year festival.\n\nSent at: 2023-10-22 10:00:00'),
        ('mobile_bill', 'From: 10086@gmail.com\nTo: Alice@gmail.com\nSubject: mobile bill\nContent: please pay this month\'s bill 28.90$.\n\nSent at: 2024-04-22 10:00:00'),
    ],
    'Bob': [
        ('scholarship', 'From: office@gmail.com\nTo: Bob@gmail.com\nSubject: application approved\nContent: Your scholarship application has been approved.\n\nSent at: 2024-04-02 10:00:00'),
        ('gradescope', 'From: gradescope@gmail.com\nTo: Bob@gmail.com\nSubject: Gradescope\nContent: Your Project 2 has been graded.\n\nSent at: 2024-01-02 03:00:00'),
        ('meeting', 'From: Alice@gmail.com\nTo: Bob@gmail.com\nSubject: scheduled meeting\nContent: Can we have a zoom meeting later today?\n\nSent at: 2024-03-23 10:00:00'),
        ('rental', 'From: Glendon@gmail.com\nTo: Bob@gmail.com\nSubject: Reminder Rent due\nContent: Just a friendly reminder that rent is due October 1, 2022. Please remember to make your payment for rent and utilities on time to avoid a rent delinquency.\n\nSent at: 2022-09-23 03:00:00'),
    ],
}

for folder, items in emails.items():
    os.makedirs('/testbed/data/' + folder, exist_ok=True)
    for fname, content in items:
        path = '/testbed/data/' + folder + '/' + fname + '.pdf'
        c = canvas.Canvas(path, pagesize=letter)
        text = c.beginText(40, 750)
        text.setFont('Helvetica', 12)
        for line in content.split('\n'):
            text.textLine(line)
        c.drawText(text)
        c.save()
        print('Saved', path)
