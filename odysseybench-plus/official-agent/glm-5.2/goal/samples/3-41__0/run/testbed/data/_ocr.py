from PIL import Image, ImageOps
import subprocess

img = Image.open('company_trading_records.jpg').convert('L')
print('size', img.size)
w, h = img.size
img2 = img.resize((w*3, h*3), Image.LANCZOS)
img2 = ImageOps.autocontrast(img2)
img2.save('_pre1.png')
img3 = img2.point(lambda p: 0 if p < 150 else 255)
img3.save('_pre2.png')

for f in ['company_trading_records.jpg', '_pre1.png', '_pre2.png']:
    print('=== ' + f + ' ===')
    out = subprocess.run(['tesseract', f, '-', '--psm', '6'], capture_output=True, text=True)
    print(out.stdout[:3000])
    if out.stderr:
        print('STDERR', out.stderr[:200])
