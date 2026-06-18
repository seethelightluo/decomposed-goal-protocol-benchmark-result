from PIL import Image
img = Image.open('/testbed/data/transcripts.png').convert('L')
img.save('/testbed/data/transcripts_gray.png')
try:
    import pytesseract
    text = pytesseract.image_to_string(img)
    print(text)
except Exception as e:
    print('pytesseract failed:', e)
