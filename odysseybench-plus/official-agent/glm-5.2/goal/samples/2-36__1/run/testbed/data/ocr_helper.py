from PIL import Image

path = '/testbed/data/transcripts.png'
im = Image.open(path)
print('size:', im.size, 'mode:', im.mode, 'format:', im.format)

try:
    import pytesseract
    txt = pytesseract.image_to_string(im)
    print('--- TESSERACT TEXT START ---')
    print(txt)
    print('--- TESSERACT TEXT END ---')
except Exception as e:
    print('pytesseract error:', repr(e))
