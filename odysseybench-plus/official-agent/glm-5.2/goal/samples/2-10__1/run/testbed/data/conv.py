from PIL import Image
im = Image.open('/testbed/data/students_ids.jpg')
print('format', im.format, 'size', im.size, 'mode', im.mode)
im.save('/testbed/data/students_ids.png')
print('saved png')
