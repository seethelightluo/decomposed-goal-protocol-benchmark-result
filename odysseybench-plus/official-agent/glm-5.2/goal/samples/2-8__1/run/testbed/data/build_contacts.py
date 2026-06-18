import pytesseract
from PIL import Image, ImageOps, ImageFilter

def preprocess(im):
    if im.mode != 'L':
        im = im.convert('L')
    im = ImageOps.autocontrast(im)
    im = im.filter(ImageFilter.SHARPEN)
    w, h = im.size
    im = im.resize((w*2, h*2), Image.LANCZOS)
    im = ImageOps.autocontrast(im)
    return im

for fn in ['Bob_card.png', 'John_card.jpg']:
    im = Image.open('/testbed/data/' + fn)
    txt = pytesseract.image_to_string(preprocess(im))
    print('====' + fn + '====')
    print(txt)
