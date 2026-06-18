from PIL import Image, ImageEnhance, ImageFilter
img = Image.open('/testbed/data/transcripts.png').convert('L')
w, h = img.size
# Enhance contrast and split into 4 quadrants for better OCR
enh = ImageEnhance.Contrast(img).enhance(2.0)
parts = [
    ('q1', enh.crop((0, 0, w//2, h//2))),
    ('q2', enh.crop((w//2, 0, w, h//2))),
    ('q3', enh.crop((0, h//2, w//2, h))),
    ('q4', enh.crop((w//2, h//2, w, h))),
]
for name, p in parts:
    pw, ph = p.size
    p.resize((pw*2, ph*2)).save(f'/testbed/data/transcripts_{name}.png')
print('done')
