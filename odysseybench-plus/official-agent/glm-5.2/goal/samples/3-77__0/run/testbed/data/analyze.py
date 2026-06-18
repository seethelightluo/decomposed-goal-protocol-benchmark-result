from PIL import Image
import numpy as np
img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
w, h = img.size
arr = np.array(img)
print('Image size:', w, h)
# Crop strips
title = img.crop((0, 0, w, int(h*0.10)))
xaxis = img.crop((0, int(h*0.88), w, h))
yaxis = img.crop((0, int(h*0.10), int(w*0.15), int(h*0.88)))
title.save('/testbed/data/region_title.png')
xaxis.save('/testbed/data/region_xaxis.png')
yaxis.save('/testbed/data/region_yaxis.png')
# Downscale whole image to small grayscale for OCR feasibility
small = img.resize((w//2, h//2))
small.convert('L').save('/testbed/data/region_full_small.png')
print('Saved targeted regions')
# Analyze color distribution to find non-white, non-black (data line) pixels
print('Unique colors sample (top 20 by count):')
flat = arr.reshape(-1, 3)
colors, counts = np.unique(flat, axis=0, return_counts=True)
idx = np.argsort(-counts)[:20]
for i in idx:
    print(colors[i], counts[i])
