import urllib.request
import re
import os

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def download_file(url, local_path):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp, open(local_path, 'wb') as out:
            out.write(resp.read())
        print(f"Downloaded: {local_path} ({os.path.getsize(local_path)} bytes)")
        return True
    except Exception as e:
        print(f"Failed {url}: {e}")
        return False

# Target key product pages
urls = {
    'duckbill': 'https://gutstertools.com/product/duckbill-deck-wrecker/',
    'trex': 'https://gutstertools.com/product/15%e2%80%b3-t-rex-ripper-staple-nail-extractor/',
    'breathetect': 'https://gutstertools.com/product/breathetect-floor-and-surface-film-protection/',
    'bengal': 'https://gutstertools.com/product/bengal-board-heavy-duty-floor-protection-paper/',
    'tight30': 'https://gutstertools.com/product/30-tight-space-demo-bar/',
    'versatile48': 'https://gutstertools.com/product/48-versatile-demo-bar/'
}

for name, page_url in urls.items():
    try:
        req = urllib.request.Request(page_url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            # Look for full sized images (not thumbnails)
            matches = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\s]+\.(?:png|jpg|jpeg|webp)', html, re.I)
            clean_matches = [m for m in matches if not any(dim in m for dim in ['-100x', '-150x', '-300x', '-1x1'])]
            if clean_matches:
                print(f"Found {len(clean_matches)} for {name}")
                ext = clean_matches[0].split('.')[-1]
                download_file(clean_matches[0], f"d:/Guster website/assets/{name}_main.{ext}")
                if len(clean_matches) > 1:
                    ext2 = clean_matches[1].split('.')[-1]
                    download_file(clean_matches[1], f"d:/Guster website/assets/{name}_detail.{ext2}")
    except Exception as e:
        print(f"Error {name}: {e}")
