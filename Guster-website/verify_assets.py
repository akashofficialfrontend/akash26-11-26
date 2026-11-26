import re
import os

with open('d:/Guster website/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

imgs = re.findall(r'src=["\'](assets/[^"\']+)["\']', html)
print(f"Total img src tags: {len(imgs)}")
all_ok = True
for img in sorted(list(set(imgs))):
    p = os.path.join('d:/Guster website', img)
    if not os.path.exists(p):
        print(f"MISSING: {img}")
        all_ok = False
    else:
        print(f"EXISTS: {img} ({os.path.getsize(p)} bytes)")

# Also check JS references
js_imgs = re.findall(r'img:\s*["\'](assets/[^"\']+)["\']', html)
for img in sorted(list(set(js_imgs))):
    p = os.path.join('d:/Guster website', img)
    if not os.path.exists(p):
        print(f"MISSING IN JS: {img}")
        all_ok = False
    else:
        print(f"EXISTS IN JS: {img} ({os.path.getsize(p)} bytes)")

if all_ok:
    print("ALL ASSETS 100% VERIFIED!")
