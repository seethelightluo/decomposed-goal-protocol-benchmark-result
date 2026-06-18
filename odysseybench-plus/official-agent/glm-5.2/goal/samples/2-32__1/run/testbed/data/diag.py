from PIL import Image
img = Image.open('/testbed/data/company_trading_records.jpg').convert('L')
img2 = img.resize((img.width*4, img.height*4), Image.LANCZOS)
img2 = img2.point(lambda x: 0 if x < 128 else 255, '1')
img2.save('/testbed/data/trading_proc.png')
# ASCII preview
small = img.resize((100, int(100*img.height/img.width)), Image.LANCZOS)
px = small.load()
lines = []
for y in range(small.height):
    lines.append(''.join('#' if px[x,y]<128 else '.' for x in range(small.width)))
open('/testbed/data/trading_diag.txt','w').write('\n'.join(lines))
