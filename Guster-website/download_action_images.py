import urllib.request
import os
from PIL import Image

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

targets = [
    ('action_002', 'https://gutstertools.com/wp-content/uploads/2025/12/image_002-829x1024.jpg'),
    ('action_004', 'https://gutstertools.com/wp-content/uploads/2025/12/image_004-768x960.jpg'),
    ('action_005', 'https://gutstertools.com/wp-content/uploads/2025/12/image_005-1024x1024.jpg'),
    ('action_003', 'https://gutstertools.com/wp-content/uploads/2025/12/image_003-768x768.jpg'),
    ('rect_175', 'https://gutstertools.com/wp-content/uploads/2026/07/Rectangle-175.webp'),
    ('rsw_600', 'https://gutstertools.com/wp-content/uploads/2025/12/rsw_600cg_true.webp'),
]

for name, url in targets:
    try:
        req = urllib.request.Request(url, headers=headers)
        ext = url.split('.')[-1]
        out_path = f'd:/Guster website/assets/{name}.{ext}'
        with urllib.request.urlopen(req, timeout=15) as resp, open(out_path, 'wb') as f:
            f.write(resp.read())
        im = Image.open(out_path)
        print(f"Downloaded {name}: {im.size} {im.format} ({os.path.getsize(out_path)} bytes)")
    except Exception as e:
        print(f"Error {name}: {e}")
