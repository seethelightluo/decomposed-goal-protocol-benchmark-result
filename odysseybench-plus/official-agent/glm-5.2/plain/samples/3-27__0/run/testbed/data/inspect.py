from PIL import Image
img = Image.open('/testbed/data/Bob_card.png')
print(img.size, img.mode, img.format)
