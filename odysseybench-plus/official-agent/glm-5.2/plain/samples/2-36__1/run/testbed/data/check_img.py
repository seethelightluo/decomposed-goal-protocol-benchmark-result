from PIL import Image
img = Image.open('/testbed/data/transcripts.png')
print(img.size, img.mode, img.format)
