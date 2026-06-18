from PIL import Image
img = Image.open(/testbed/data/Bob_card.png)
img = img.convert(L).resize((img.width*5, img.height*5), Image.LANCZOS)
img.save(/testbed/data/Bob_card_big.png)
print(saved, img.size)
