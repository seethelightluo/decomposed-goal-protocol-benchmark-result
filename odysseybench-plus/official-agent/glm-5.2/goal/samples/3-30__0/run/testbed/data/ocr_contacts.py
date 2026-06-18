from PIL import Image
import pytesseract

files = ['Bob_card.png', 'John_card.jpg', 'Tom_card.png']
for f in files:
    path = '/testbed/data/' + f
    print('===== ' + f + ' =====')
    img = Image.open(path)
    img2 = img.convert('L').resize((img.width*4, img.height*4), Image.LANCZOS)
    for psm in [4, 6, 11]:
        print('--- psm ' + str(psm) + ' ---')
        txt = pytesseract.image_to_string(img2, config='--psm ' + str(psm))
        print(txt)
