from PIL import Image
Image.open('/testbed/data/car_trading.png').convert('RGB').save('/testbed/data/car_trading.jpg', quality=95)
print('done')
