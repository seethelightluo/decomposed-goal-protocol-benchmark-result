from PIL import Image, ImageDraw
img = Image.new('RGB', (700, 300), color=(255, 255, 255))
d = ImageDraw.Draw(img)
lines = [
    'Company Revenue Analysis',
    'Years with Revenue > $4,000,000: 3',
    '',
    'Year    Revenue ($)',
    '2004    4,439,044',
    '2014    4,983,791',
    '2015    4,611,210',
]
y = 30
for line in lines:
    d.text((40, y), line, fill=(0, 0, 0))
    y += 30
img.save('/testbed/data/revenues.jpg', 'JPEG')
print('saved')
