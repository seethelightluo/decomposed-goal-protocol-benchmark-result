from PIL import Image, ImageDraw
img = Image.new('RGB', (640, 320), color=(255,255,255))
d = ImageDraw.Draw(img)
d.text((20,20), 'Common Events for Bob and Tom', fill=(0,0,0))
d.text((20,80), '1. class: 2024-05-01 16:00-18:00', fill=(0,0,0))
d.text((20,140), '2. dinner: 2024-05-01 18:30-19:30', fill=(0,0,0))
img.save('/testbed/data/common_events.jpg')
