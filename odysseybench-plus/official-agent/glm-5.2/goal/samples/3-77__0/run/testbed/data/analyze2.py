from PIL import Image
import numpy as np

img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
non_white = np.any(arr < 200, axis=2)

# Band 2 region: y=772..3375, x=236..1167
y0, y1 = 772, 3375
x0, x1 = 236, 1167
region = non_white[y0:y1+1, x0:x1+1]
rh, rw = region.shape
print('Band2 region size (w,h):', rw, rh)

# Per-row content count in band 2 (every 50 rows)
rowc = region.sum(axis=1)
print('\n=== Row profile (relative y, abs y, count) ===')
for ry in range(0, rh, 50):
    print(ry, y0+ry, rowc[ry])

# Per-col content count in band 2 (every 30 cols)
colc = region.sum(axis=0)
print('\n=== Col profile (rel x, abs x, count) ===')
for rx in range(0, rw, 30):
    print(rx, x0+rx, colc[rx])
