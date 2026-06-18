from PIL import Image
img = Image.open('/testbed/data/car_trading.png').convert('RGB')
print('size', img.size)
w, h = img.size
# Split into 4 vertical chunks
n = 4
for i in range(n):
    left = i * w // n
    right = (i+1) * w // n
    crop = img.crop((left, 0, right, h))
    # Upscale 2x
    crop = crop.resize((crop.width*2, crop.height*2))
    crop.save(f'/testbed/data/car_chunk_{i}.jpg', quality=95)
print('done')
