import urllib.request
import re
import os
import json

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

os.makedirs('d:/Guster website/assets', exist_ok=True)

def download_file(url, local_path):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp, open(local_path, 'wb') as out_file:
            out_file.write(resp.read())
        print(f"Downloaded: {local_path} ({os.path.getsize(local_path)} bytes)")
        return True
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False

# Fetch 60" demo bar page
req = urllib.request.Request('https://gutstertools.com/product/60-flooring-demo-bar/', headers=headers)
try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        with open('d:/Guster website/product_60_dump.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("60-inch demo bar page saved.")
        
        # Find all image links
        imgs = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\']+\.(?:png|jpg|jpeg|webp)', html, re.I)
        unique_imgs = list(dict.fromkeys(imgs))
        print(f"Found {len(unique_imgs)} images on 60-inch product page:")
        for idx, img_url in enumerate(unique_imgs[:15]):
            print(f"  {idx}: {img_url}")
            ext = img_url.split('.')[-1]
            download_file(img_url, f"d:/Guster website/assets/prod60_{idx}.{ext}")
except Exception as e:
    print(f"Error: {e}")

# Also find logo from homepage
try:
    with open('d:/Guster website/homepage_dump.html', 'r', encoding='utf-8') as f:
        hp_html = f.read()
    logo_matches = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\']*logo[^"\']*\.(?:png|jpg|jpeg|svg|webp)', hp_html, re.I)
    print("Logo matches:", logo_matches)
    for idx, l_url in enumerate(logo_matches):
        ext = l_url.split('.')[-1]
        download_file(l_url, f"d:/Guster website/assets/logo_{idx}.{ext}")
except Exception as e:
    print(f"Logo error: {e}")
