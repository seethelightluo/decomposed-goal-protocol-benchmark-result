from PIL import Image
import numpy as np

img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
print('Image size (w,h):', w, h)

# Find non-white pixels (any color significantly different from white)
non_white = np.any(arr < 200, axis=2)
print('Total non-white pixels:', non_white.sum())

# Find rows and columns with content to locate plot area
row_counts = non_white.sum(axis=1)
col_counts = non_white.sum(axis=0)

# Print row profile (every 100 rows) to find top/bottom of plot
print('\n=== Row profile (y, count) ===')
for y in range(0, h, 150):
    print(y, row_counts[y])

print('\n=== Col profile (x, count) ===')
for x in range(0, w, 150):
    print(x, col_counts[x])
