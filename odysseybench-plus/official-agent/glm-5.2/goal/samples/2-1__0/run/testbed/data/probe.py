import shutil, sys
print('py', sys.version.split()[0])
print('tesseract_bin', shutil.which('tesseract'))
print('convert_bin', shutil.which('convert'))
for m in ['PIL','pytesseract','fitz','reportlab','cv2','easyocr','numpy']:
    try:
        mod = __import__(m)
        print('module', m, 'OK', getattr(mod, '__version__', ''))
    except Exception as e:
        print('module', m, 'MISSING')
try:
    from PIL import Image
    im = Image.open('/testbed/data/power_failure_notification.jpg')
    print('img', im.format, im.size, im.mode)
except Exception as e:
    print('img_err', repr(e))
