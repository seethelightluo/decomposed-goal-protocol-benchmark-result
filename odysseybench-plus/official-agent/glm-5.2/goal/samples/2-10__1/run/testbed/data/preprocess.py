from PIL import Image, ImageOps, ImageFilter
im = Image.open('/testbed/data/students_ids.jpg').convert('L')
im = im.resize((im.width*3, im.height*3), Image.LANCZOS)
im = im.point(lambda x: 0 if x < 150 else 255, '1')
im.save('/testbed/data/students_ids_thresh.png')
print('saved threshold image', im.size)
