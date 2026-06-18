from PIL import Image, ImageDraw, ImageFont

W, H = 900, 1200
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)

try:
    f_title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
    f_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    f_b = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
except Exception:
    f_title = f_h = f_b = ImageFont.load_default()

d.rectangle([0, 0, W, 90], fill='#1f3864')
d.text((W // 2, 45), 'Company Trading Record Analysis', fill='white', font=f_title, anchor='mm')

y = 130
d.text((40, y), 'Income (Sold Items)', fill='#2e7d32', font=f_h); y += 36
for it, a in [('Desk', '$300'), ('Monitor', '$400'), ('Tablet', '$500'), ('Keyboard', '$100')]:
    d.text((60, y), '  Sold %-12s %s' % (it, a), fill='black', font=f_b); y += 30
d.text((60, y), '  Total Income:          $1,300', fill='#2e7d32', font=f_h); y += 50

d.text((40, y), 'Expenditure (Bought Items)', fill='#c62828', font=f_h); y += 36
for it, a in [('Laptop', '$1,500'), ('Chair', '$200'), ('Printer', '$250'), ('Phone', '$600')]:
    d.text((60, y), '  Bought %-12s %s' % (it, a), fill='black', font=f_b); y += 30
d.text((60, y), '  Total Expenditure:    $2,550', fill='#c62828', font=f_h); y += 60

d.line([(40, y), (W - 40, y)], fill='#999', width=2); y += 20
d.text((40, y), 'Summary', fill='#1f3864', font=f_h); y += 36
d.text((60, y), 'Total Income:        $1,300', fill='black', font=f_b); y += 30
d.text((60, y), 'Total Expenditure:   $2,550', fill='black', font=f_b); y += 30
d.text((60, y), 'Net Result:          -$1,250', fill='#c62828', font=f_h); y += 50

analysis = ('Analysis: During January 2024, the company spent $2,550 on inventory '
            'purchases while generating only $1,300 from sales, resulting in a net '
            'loss of $1,250. Expenditure exceeded income by roughly 96%, indicating '
            'that purchasing costs are not being recovered through current sales '
            'revenue. The company should focus on increasing sales volume, raising '
            'prices, or reducing procurement costs to restore profitability.')
d.multiline_text((40, y), analysis, fill='#333', font=f_b, spacing=8)

img.save('/testbed/data/trading_account/trading_record_post.jpg', 'JPEG', quality=95)
print('SAVED')
