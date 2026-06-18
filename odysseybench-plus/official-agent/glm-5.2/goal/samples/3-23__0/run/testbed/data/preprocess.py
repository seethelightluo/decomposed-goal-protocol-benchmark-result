from PIL import Image, ImageOps
img = Image.open('/testbed/data/homework.jpg')
print('Original mode:', img.mode, 'size:', img.size)
gray = ImageOps.grayscale(img)
# upscale 2x
w, h = gray.size
gray2 = gray.resize((w*2, h*2), Image.LANCZOS)
gray2.save('/testbed/data/homework_pp.png')
print('Saved preprocessed image')
