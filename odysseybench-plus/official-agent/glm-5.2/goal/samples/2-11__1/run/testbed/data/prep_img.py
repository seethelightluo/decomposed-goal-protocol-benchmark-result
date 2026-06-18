from PIL import Image
im = Image.open('/testbed/data/company_trading_records.jpg').convert('RGB')
im2 = im.resize((im.width*2, im.height*2), Image.LANCZOS)
im2.save('/testbed/data/company_trading_records.png', format='PNG')
print('saved', im2.size)
