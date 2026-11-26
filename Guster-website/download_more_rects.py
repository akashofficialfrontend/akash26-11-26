import urllib.request
import os
from PIL import Image

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

targets = [
    ('rect_173', 'https://gutstertools.com/wp-content/uploads/2025/12/Rectangle-173.png'),
    ('rect_3', 'https://gutstertools.com/wp-content/uploads/2025/12/Rectangle-3.png'),
    ('innovation', 'https://gutstertools.com/wp-content/uploads/2026/08/Innovation.webp')
]

for name, url in targets:
    try:
        req = urllib.request.Request(url, headers=headers)
        ext = url.split('.')[-1]
        out_p = f'd:/Guster website/assets/{name}.{ext}'
        with urllib.request.urlopen(req, timeout=15) as resp, open(out_p, 'wb') as f:
            f.write(resp.read())
        im = Image.open(out_p)
        print(f"Downloaded {name}: {im.size} {im.format} ({os.path.getsize(out_p)} bytes)")
    except Exception as e:
        print(f"Error {name}: {e}")
