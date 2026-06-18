from PIL import Image, ImageOps, ImageFilter
import pytesseract
img = Image.open('/testbed/data/business_travel_notification.jpg').convert('L')
img = ImageOps.autocontrast(img)
img = img.resize((img.size[0]*5, img.size[1]*5), Image.LANCZOS)
img = img.filter(ImageFilter.SHARPEN)
print(pytesseract.image_to_string(img))
