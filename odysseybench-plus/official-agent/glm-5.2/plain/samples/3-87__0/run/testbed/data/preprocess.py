from PIL import Image
img = Image.open('/testbed/data/transcripts.png').convert('L')
w, h = img.size
print('size', w, h)
# Save grayscale full
img.save('/testbed/data/transcripts_gray.png')
# Split into top and bottom halves
img.crop((0, 0, w, h//2)).save('/testbed/data/transcripts_top.png')
img.crop((0, h//2, w, h)).save('/testbed/data/transcripts_bottom.png')
# Upscale 2x
img.resize((w*2, h*2)).save('/testbed/data/transcripts_big.png')
print('done')
