import pytesseract
from PIL import Image, ImageOps

for f in ['Bob_card.png', 'John_card.jpg', 'Tom_card.png']:
    print('==========', f, '==========')
    img = Image.open(f)
    print('size', img.size, 'mode', img.mode)
    for psm in [3, 4, 6, 11]:
        try:
            txt = pytesseract.image_to_string(img, config='--psm ' + str(psm))
            print('--- psm', psm, '---')
            print(txt)
        except Exception as e:
            print('ERR', e)
    g = img.convert('L')
    g = ImageOps.autocontrast(g)
    g = g.resize((g.width*3, g.height*3))
    g = g.point(lambda x: 0 if x < 140 else 255)
    print('--- preprocessed psm6 ---')
    print(pytesseract.image_to_string(g, config='--psm 6'))
    print()
