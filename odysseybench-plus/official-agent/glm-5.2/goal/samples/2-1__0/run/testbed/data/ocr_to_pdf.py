import pytesseract, fitz, os
from PIL import Image

img_path = '/testbed/data/power_failure_notification.jpg'
pdf_path = '/testbed/data/power_failure.pdf'

im = Image.open(img_path)
# Try OCR with default and PSM 6 if needed
text = pytesseract.image_to_string(im)
if not text.strip():
    text = pytesseract.image_to_string(im, config='--psm 6')
if not text.strip():
    text = pytesseract.image_to_string(im, config='--psm 11')

print('===OCR_TEXT===')
print(text)
print('===END===')

# Build PDF with extracted text
doc = fitz.open()
page = doc.new_page(width=595, height=842)
rc = page.insert_text((72, 72), text, fontsize=11)
doc.save(pdf_path)
doc.close()

print('PDF saved:', os.path.exists(pdf_path), 'size:', os.path.getsize(pdf_path))
