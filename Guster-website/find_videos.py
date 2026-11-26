import re
import urllib.request

with open('d:/Guster website/homepage_dump.html', 'r', encoding='utf-8') as f:
    hp = f.read()

# Look for youtube video IDs
yt_ids = re.findall(r'(?:youtube\.com/(?:embed/|watch\?v=)|youtu\.be/)([a-zA-Z0-9_-]{11})', hp)
print("YouTube Video IDs on homepage:", list(set(yt_ids)))

with open('d:/Guster website/product_60_dump.html', 'r', encoding='utf-8') as f:
    p60 = f.read()

yt_p60 = re.findall(r'(?:youtube\.com/(?:embed/|watch\?v=)|youtu\.be/)([a-zA-Z0-9_-]{11})', p60)
print("YouTube Video IDs on 60\" page:", list(set(yt_p60)))

# Also check action images from wp-content
imgs = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\'\s]+\.(?:jpg|png|webp)', hp + p60, re.I)
clean = [i for i in list(set(imgs)) if not any(x in i for x in ['-100x', '-150x', '-300x', 'logo'])]
print(f"Found {len(clean)} clean images:")
for i in clean[:15]:
    print(" ", i)
