import re

with open('d:/Guster website/homepage_dump.html', 'r', encoding='utf-8') as f:
    hp = f.read()

with open('d:/Guster website/product_60_dump.html', 'r', encoding='utf-8') as f:
    p60 = f.read()

imgs = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\'\s]+\.(?:jpg|png|webp|jpeg)', hp + p60, re.I)
clean = sorted(list(set([i for i in imgs if not any(x in i for x in ['-100x', '-150x', '-300x'])])))
print(f"Total unique images: {len(clean)}")
for i in clean:
    print(" ", i)
