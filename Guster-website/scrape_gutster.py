import urllib.request
import re
import os
import json

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def fetch_url(url):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

homepage = fetch_url('https://gutstertools.com/')
if homepage:
    print(f"Homepage fetched successfully ({len(homepage)} bytes)")
    
    # Save homepage html for reference
    with open('d:/Guster website/homepage_dump.html', 'w', encoding='utf-8') as f:
        f.write(homepage)
        
    imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', homepage, re.I)
    print(f"Found {len(imgs)} images on homepage")
    
    links = re.findall(r'href=["\']([^"\']+)["\']', homepage, re.I)
    unique_links = sorted(list(set(links)))
    print(f"Found {len(unique_links)} unique links:")
    for l in unique_links:
        if any(w in l.lower() for w in ['product', 'shop', 'demo', 'wreck', 'ripper', 'staple', 'tect', 'bengal', 'dealer', 'about']):
            print("  ", l)
