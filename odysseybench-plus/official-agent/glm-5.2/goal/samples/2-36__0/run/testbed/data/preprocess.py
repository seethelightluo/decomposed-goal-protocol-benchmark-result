from PIL import Image
im = Image.open('/testbed/data/transcripts.png').convert('RGB')
im = im.resize((im.width*2, im.height*2), Image.LANCZOS)
im.save('/testbed/data/transcripts_rgb.png')
print('saved', im.size)
