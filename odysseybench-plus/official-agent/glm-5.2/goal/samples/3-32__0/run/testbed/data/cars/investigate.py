import os

# Check image
img_path = '/testbed/data/cars/car_inventory.png'
print('IMG_EXISTS:', os.path.exists(img_path), 'SIZE:', os.path.getsize(img_path) if os.path.exists(img_path) else 'N/A')

# Check PDF text
try:
    import subprocess
    r = subprocess.run(['pdftotext', '-layout', '/testbed/data/car_inventory.pdf', '-'], capture_output=True, text=True)
    print('PDFTOTEXT_RC:', r.returncode)
    print('PDFTOTEXT_LEN:', len(r.stdout))
    print('PDFTOTEXT_STDOUT:', repr(r.stdout[:3000]))
    print('PDFTOTEXT_STDERR:', repr(r.stderr[:500]))
except Exception as e:
    print('PDFTOTEXT_ERR:', e)

# Image dimensions
try:
    from PIL import Image
    img = Image.open(img_path)
    print('IMG_SIZE:', img.size, 'IMG_MODE:', img.mode)
except Exception as e:
    print('IMG_OPEN_ERR:', e)

# PDF info
try:
    import subprocess
    r = subprocess.run(['pdfinfo', '/testbed/data/car_inventory.pdf'], capture_output=True, text=True)
    print('PDFINFO_RC:', r.returncode)
    print('PDFINFO_STDOUT:', r.stdout[:1000])
except Exception as e:
    print('PDFINFO_ERR:', e)
