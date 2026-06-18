from PIL import Image
import pytesseract
img = Image.open('/testbed/data/school_policy.jpg')
text = pytesseract.image_to_string(img)
print(text)
