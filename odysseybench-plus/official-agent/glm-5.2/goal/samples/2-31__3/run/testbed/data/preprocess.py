from PIL import Image, ImageOps, ImageFilter
im = Image.open('/testbed/data/students_scores.jpg').convert('L')
im = im.resize((im.width*4, im.height*4), Image.LANCZOS)
im = im.point(lambda x: 0 if x < 140 else 255, '1')
im.save('/testbed/data/students_scores_proc.png')
print(im.size)
