import re
import os

with open('d:/Guster website/homepage_dump.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find header area
header_match = re.search(r'<header[^>]*>(.*?)</header>', html, re.DOTALL | re.I)
if header_match:
    header_html = header_match.group(1)
    print("Found <header> tag!")
    # Find images in header
    imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', header_html, re.I)
    print("Header images:", imgs)
    
    # Find links in header
    links = re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', header_html, re.DOTALL | re.I)
    print("Header links:")
    for href, text in links:
        clean = re.sub(r'<[^>]+>', '', text).strip()
        if clean:
            print(f"  {clean} -> {href}")
else:
    print("No <header> tag found, looking for logo in entire page...")
    logos = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\']*(?:logo|gutster)[^"\']*\.(?:png|jpg|svg|webp)', html, re.I)
    print("Logo matches:", list(set(logos)))

# Also find menu lists
menus = re.findall(r'<ul[^>]+class=["\'][^"\']*(?:menu|nav)[^"\']*["\'][^>]*>(.*?)</ul>', html, re.DOTALL | re.I)
print(f"Found {len(menus)} menu <ul> lists")
for idx, m in enumerate(menus[:3]):
    print(f"--- Menu {idx} ---")
    items = re.findall(r'<li[^>]*>.*?<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', m, re.DOTALL | re.I)
    for href, text in items[:15]:
        clean = re.sub(r'<[^>]+>', '', text).strip()
        if clean:
            print(f"  {clean} -> {href}")
