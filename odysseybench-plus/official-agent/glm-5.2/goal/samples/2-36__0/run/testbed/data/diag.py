from PIL import Image
im = Image.open('/testbed/data/transcripts.png')
print('size=', im.size, 'mode=', im.mode, 'format=', im.format)
