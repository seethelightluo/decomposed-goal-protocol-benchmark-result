from PIL import Image, ImageEnhance, ImageFilter
import pytesseract
import shutil, os

src = '/testbed/data/company_trading_records.jpg'
img = Image.open(src)
print('MODE', img.mode, 'SIZE', img.size)

# Try various preprocessing
variants = {}
variants['raw'] = img
variants['gray'] = img.convert('L')
variants['bw'] = img.convert('L').point(lambda x: 0 if x < 140 else 255, '1')
variants['upscale_gray'] = img.convert('L').resize((img.width*2, img.height*2))
variants['contrast'] = ImageEnhance.Contrast(img.convert('L')).enhance(2.0)

for name, im in variants.items():
    print('===== VARIANT', name, im.mode, im.size, '=====')
    for psm in [6, 4, 3, 11, 12]:
        try:
            txt = pytesseract.image_to_string(im, config='--psm '+str(psm))
        except Exception as e:
            txt = 'ERR:'+str(e)
        print('--- psm', psm, '---')
        print(txt)
