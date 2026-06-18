import fitz

pdf_path = '/testbed/data/car_inventory.pdf'

# Render high-res image at 300 DPI
doc = fitz.open(pdf_path)
page = doc[0]
zoom = 300/72
mat = fitz.Matrix(zoom, zoom)
pix = page.get_pixmap(matrix=mat)
pix.save('/testbed/data/cars/car_inventory_hires.png')
print('HIRES_SAVED:', pix.width, 'x', pix.height)

# Extract words with positions
words = page.get_text('words')  # x0, y0, x1, y1, word, block_no, line_no, word_no
print('TOTAL_WORDS:', len(words))

# Group words by line (y0 position)
from collections import defaultdict
lines = defaultdict(list)
for w in words:
    x0, y0, x1, y1, text, block_no, line_no, word_no = w
    key = (block_no, line_no, round(y0, 1))
    lines[key].append((x0, x1, text))

# Sort lines by y position
sorted_keys = sorted(lines.keys(), key=lambda k: k[2])

print('=== ALL LINES WITH X POSITIONS ===')
for k in sorted_keys[:80]:
    items = sorted(lines[k], key=lambda x: x[0])
    parts = [f'[{round(x0,1)}-{round(x1,1)}]{t}' for x0, x1, t in items]
    print(f'Y={round(k[2],1)}:', ' | '.join(parts))

# Also dump raw words to a file for parsing
with open('/testbed/data/cars/words_raw.txt', 'w') as f:
    for w in words:
        f.write(f'{w[0]:.2f}\t{w[1]:.2f}\t{w[2]:.2f}\t{w[3]:.2f}\t{w[4]}\t{w[5]}\t{w[6]}\t{w[7]}\n')
print('WORDS_RAW_SAVED')
