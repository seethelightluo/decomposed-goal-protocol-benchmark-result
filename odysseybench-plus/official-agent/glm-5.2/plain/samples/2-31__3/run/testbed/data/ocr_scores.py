from PIL import Image, ImageEnhance
img = Image.open(students_scores.jpg).convert(L)
img = img.resize((img.size[0]*3, img.size[1]*3), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(2.0)
img.save(students_scores_big.png)
