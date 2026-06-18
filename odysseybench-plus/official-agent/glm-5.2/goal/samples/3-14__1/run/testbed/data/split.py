from PIL import Image
im = Image.open('/testbed/data/combined_notifications.jpg')
w, h = im.size
top = im.crop((0, 0, w, h//2))
bot = im.crop((0, h//2, w, h))
top.save('/testbed/data/combined_top.jpg')
bot.save('/testbed/data/combined_bottom.jpg')
print('saved top', top.size, 'bottom', bot.size)
