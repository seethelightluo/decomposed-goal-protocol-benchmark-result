from PIL import Image
import numpy as np

img = Image.open('/testbed/data/house_price_index.jpg').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
dark = np.array(img.convert('L')) < 100

# Plot area: data roughly x in [470, 560], y in [1500, 2580]
# Trace the data line - find centroid of dark pixels in each row, but exclude axis frame cols
# Axis cols are persistent across many rows: x~485-506 (left axis), x~620-684 (right axis)
# Data line is between

# Find left/right axis columns (vertical lines)
col_dark = dark.sum(axis=0)
vcols = np.where(col_dark > 800)[0]
print('Strong vertical columns (axis):', vcols[:30], '...' if len(vcols)>30 else '')

# The data line is the curve. Scan rows in data band and find dark pixels NOT in axis cols
axis_cols = set()
for c in vcols:
    axis_cols.add(c)
    axis_cols.add(c+1)
    axis_cols.add(c-1)

data_points = []
for y in range(1480, 2600):
    rowpix = np.where(dark[y, 460:580])[0] + 460
    # filter axis cols
    filtered = [x for x in rowpix if not any(abs(x-ac) <= 2 for ac in [492, 506])]
    if len(filtered) > 0:
        data_points.append((y, np.mean(filtered), filtered[0], filtered[-1]))

print('\nData line trace (y, mean_x, min_x, max_x):')
for y, mx, xn, xx in data_points[::20]:
    print(f'  y={y}: mean_x={mx:.1f}, range=[{xn},{xx}]')

print(f'\nTotal data rows: {len(data_points)}')
if data_points:
    xs = [p[1] for p in data_points]
    print(f'X range of data line: {min(xs):.1f} to {max(xs):.1f}')
    ys = [p[0] for p in data_points]
    print(f'Y range of data line: {min(ys)} to {max(ys)}')

# Now crop axis label regions and save upscaled for OCR
# Y-axis labels: x around 510-580 (between axes), but actual labels likely at x<485
# Let's crop left of left axis
yaxis_crop = img.crop((230, 760, 500, 3380))
yaxis_crop = yaxis_crop.resize((yaxis_crop.width*2, yaxis_crop.height*2), Image.LANCZOS)
yaxis_crop.save('/testbed/data/yaxis_labels.png')
print('\nSaved yaxis_labels.png', yaxis_crop.size)

# X-axis labels: below data area, y~2580-3380
xaxis_crop = img.crop((460, 2580, 700, 3380))
xaxis_crop = xaxis_crop.resize((xaxis_crop.width*3, xaxis_crop.height*3), Image.LANCZOS)
xaxis_crop.save('/testbed/data/xaxis_labels.png')
print('Saved xaxis_labels.png', xaxis_crop.size)

# Also crop the title band
title_crop = img.crop((230, 300, 900, 610))
title_crop = title_crop.resize((title_crop.width*2, title_crop.height*2), Image.LANCZOS)
title_crop.save('/testbed/data/title.png')
print('Saved title.png', title_crop.size)

# Crop just the plot area with data line for visual confirmation
plot_crop = img.crop((450, 1450, 600, 2600))
plot_crop = plot_crop.resize((plot_crop.width*4, plot_crop.height*4), Image.LANCZOS)
plot_crop.save('/testbed/data/plot_data.png')
print('Saved plot_data.png', plot_crop.size)
