from PIL import Image, ImageEnhance
img = Image.open('/testbed/data/transcripts.png').convert('L')
w, h = img.size
print('size', w, h)
# Crop the bottom-right area where Spring of final year appears
# last spring term is at the very bottom right
crop = img.crop((int(w*0.45), int(h*0.82), w, h))
 enh = ImageEnhance.Contrast(crop).enhance(2.0)
pw, ph = enh.size
enh.resize((pw*2, ph*2)).save('/testbed/data/last_spring.png')
print('done')
