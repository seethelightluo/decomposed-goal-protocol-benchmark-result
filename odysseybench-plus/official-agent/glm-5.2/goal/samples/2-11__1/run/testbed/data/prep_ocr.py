from PIL import Image, ImageOps, ImageFilter
import shutil, subprocess, os

src = '/testbed/data/company_trading_records.jpg'
im = Image.open(src).convert('RGB')
print('original size', im.size)

# Variant A: grayscale + 3x upscale
gray = ImageOps.grayscale(im)
big = gray.resize((gray.width*3, gray.height*3), Image.LANCZOS)
big.save('/testbed/data/ctr_gray3x.png')
print('saved gray3x', big.size)

# Variant B: grayscale + binarize (autocontrast + threshold)
ac = ImageOps.autocontrast(big)
ac.save('/testbed/data/ctr_bin3x.png')
print('saved bin3x')

# Variant C: sharpen then upscale
sharp = im.filter(ImageFilter.SHARPEN)
sharp.save('/testbed/data/ctr_sharp.png')
print('saved sharp')

# check tesseract
print('tesseract path:', shutil.which('tesseract'))
print('convert path:', shutil.which('convert'))
