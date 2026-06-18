import pytesseract
from PIL import Image
for n in ['combined_notifications.jpg', 'meeting_notification.jpg', 'power_failure_notification.jpg', 'combined_top.jpg', 'combined_bottom.jpg']:
    try:
        im = Image.open('/testbed/data/' + n)
        text = pytesseract.image_to_string(im)
        print('===', n, '===')
        print(text)
    except Exception as e:
        print('ERROR', n, repr(e))
