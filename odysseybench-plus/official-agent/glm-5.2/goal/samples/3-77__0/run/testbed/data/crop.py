from PIL import Image
img = Image.open('/testbed/data/house_price_index.jpg')
w, h = img.size
print('Size:', w, h)
regions = {
    'top_left': (0, 0, w//2, h//2),
    'top_right': (w//2, 0, w, h//2),
    'bottom_left': (0, h//2, w//2, h),
    'bottom_right': (w//2, h//2, w, h),
}
for name, box in regions.items():
    crop = img.crop(box).convert('L')
    crop.save(f'/testbed/data/crop_{name}.png')
    print('Saved', name, crop.size)
