from PIL import Image
img = Image.open('/testbed/data/Bob_card.png')
img.convert('RGB').save('/testbed/data/Bob_card.jpg', 'JPEG')
print('converted')
