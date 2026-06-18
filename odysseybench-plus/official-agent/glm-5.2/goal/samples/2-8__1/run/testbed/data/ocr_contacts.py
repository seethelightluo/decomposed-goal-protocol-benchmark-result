import pytesseract
from PIL import Image

for name in ['Bob_card.png', 'John_card.jpg']:
    print('===' + name + '===')
    txt = pytesseract.image_to_string(Image.open('/testbed/data/' + name))
    print(txt)
