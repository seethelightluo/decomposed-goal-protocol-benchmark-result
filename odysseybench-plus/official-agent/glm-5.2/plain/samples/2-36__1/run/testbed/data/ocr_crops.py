from PIL import Image
import pytesseract
img = Image.open('/testbed/data/transcripts.png').convert('L')
w,h = img.size
print('size', w, h)
for psm in [6,4,11,3]:
    print('===== PSM', psm, '=====')
    txt = pytesseract.image_to_string(img, config='--psm '+str(psm))
    print(txt)
