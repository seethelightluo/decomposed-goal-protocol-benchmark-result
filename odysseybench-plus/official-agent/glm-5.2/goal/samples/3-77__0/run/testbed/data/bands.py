from PIL import Image
import numpy as np

img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
non_white = np.any(arr < 200, axis=2)

# Find precise bounds of each content band
row_counts = non_white.sum(axis=1)
rows_with_content = np.where(row_counts > 5)[0]
print('Content rows range:', rows_with_content.min(), 'to', rows_with_content.max())

# Identify gaps to separate bands
gaps = []
prev = rows_with_content[0]
for r in rows_with_content[1:]:
    if r - prev > 50:
        gaps.append((prev, r))
    prev = r
print('Gaps between bands:', gaps)

# For each continuous band, find left/right extent
bands = []
start = rows_with_content[0]
prev = rows_with_content[0]
for r in list(rows_with_content[1:]) + [rows_with_content[-1]+100]:
    if r - prev > 50:
        bands.append((start, prev))
        start = r
    prev = r
print('Bands (y_start, y_end):', bands)

for i, (y0, y1) in enumerate(bands):
    band = non_white[y0:y1+1, :]
    cols = np.where(band.any(axis=0))[0]
    x0, x1 = cols.min(), cols.max()
    print(f'Band {i}: y=[{y0},{y1}] x=[{x0},{x1}]')
    crop = img.crop((max(0,x0-20), max(0,y0-20), min(w,x1+20), min(h,y1+20)))
    crop.save(f'/testbed/data/band_{i}.png')
    print(f'  Saved band_{i}.png size {crop.size}')
