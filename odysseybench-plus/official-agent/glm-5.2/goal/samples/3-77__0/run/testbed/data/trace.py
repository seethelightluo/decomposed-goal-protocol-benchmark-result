from PIL import Image
import numpy as np

img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
gray = np.array(img.convert('L'))

# Plot area roughly: x in [460,920], y in [1500, 2580] based on prior analysis
# Let's find the data line more precisely by looking at darkest pixels in plot region
# First, find the plot frame: long horizontal/vertical black lines

# Find vertical lines (columns with many dark pixels spanning large y-range)
dark = gray < 100
col_dark = dark.sum(axis=0)
print('Columns with >500 dark pixels (potential vertical axes):')
vcols = np.where(col_dark > 500)[0]
# Group them
groups = []
if len(vcols) > 0:
    s = vcols[0]; p = vcols[0]
    for c in vcols[1:]:
        if c - p > 10:
            groups.append((s,p)); s = c
        p = c
    groups.append((s,p))
for g in groups:
    print(f'  x=[{g[0]},{g[1]}] count={col_dark[g[0]]}')

row_dark = dark.sum(axis=1)
print('\nRows with >500 dark pixels (potential horizontal axes):')
vrows = np.where(row_dark > 500)[0]
groups_r = []
if len(vrows) > 0:
    s = vrows[0]; p = vrows[0]
    for r in vrows[1:]:
        if r - p > 10:
            groups_r.append((s,p)); s = r
        p = r
    groups_r.append((s,p))
for g in groups_r:
    print(f'  y=[{g[0]},{g[1]}] count={row_dark[g[0]]}')

# Now within plot area, scan for the data line (non-axis dark pixels)
# Assume plot bounds from above analysis
print('\n=== Scanning for data line in plot region ===')
# Use the data band y=1500..2580, x=460..920
for y in range(1480, 2600, 20):
    rowpix = np.where(dark[y, 440:940])[0]
    if len(rowpix) > 0:
        xs = rowpix + 440
        # Filter out axis columns (very persistent)
        print(f'y={y}: dark x positions (sample): {xs[:15]}')
