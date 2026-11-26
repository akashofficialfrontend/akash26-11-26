import urllib.request
import re
import os
from PIL import Image

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def download_file(url, local_path):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp, open(local_path, 'wb') as out:
            out.write(resp.read())
        print(f"Downloaded: {local_path} ({os.path.getsize(local_path)} bytes)")
        return True
    except Exception as e:
        print(f"Error {url}: {e}")
        return False

# Download original logo
logo_url = 'https://gutstertools.com/wp-content/uploads/2025/12/Sin-titulo-1.png'
download_file(logo_url, 'd:/Guster website/assets/gutster_logo_original.png')

# Let's inspect the downloaded logo
im = Image.open('d:/Guster website/assets/gutster_logo_original.png')
print('Original Logo Size:', im.size, 'Mode:', im.mode)

# Let's also check all specific product images on current site:
product_urls = [
    ('60_demo_bar', 'https://gutstertools.com/product/60-flooring-demo-bar/'),
    ('48_wall_ceiling', 'https://gutstertools.com/product/48-wall-ceiling-demo-bar/'),
    ('48_versatile', 'https://gutstertools.com/product/48-versatile-demo-bar/'),
    ('30_tight_space', 'https://gutstertools.com/product/30-tight-space-demo-bar/'),
    ('duckbill', 'https://gutstertools.com/product/duckbill-deck-wrecker/'),
    ('ripper_18', 'https://gutstertools.com/product/ripper-18-indexing-head-demo-pry-bar/'),
    ('longhorn_48', 'https://gutstertools.com/product/longhorn-48-indexing-head-demolition-bar/'),
    ('trex_15', 'https://gutstertools.com/product/15%e2%80%b3-t-rex-ripper-staple-nail-extractor/'),
    ('staple_popper', 'https://gutstertools.com/product/staple-popper-stand-up-staple-remover/'),
    ('breathetect', 'https://gutstertools.com/product/breathetect-floor-and-surface-film-protection/'),
    ('breathetect_ultra', 'https://gutstertools.com/product/breathetect-ultra-floor-and-surface-film-protection/'),
    ('versatect', 'https://gutstertools.com/product/versatect-interior-floor-and-surface-film-protection/'),
    ('carpettect', 'https://gutstertools.com/product/carpettect-carpet-protection-film/'),
    ('concretetect', 'https://gutstertools.com/product/concretetect-surface-protection-for-concrete-and-masonry-surfaces/'),
    ('bengal_board', 'https://gutstertools.com/product/bengal-board-heavy-duty-floor-protection-paper/'),
]

for name, p_url in product_urls:
    try:
        req = urllib.request.Request(p_url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            p_html = resp.read().decode('utf-8', errors='ignore')
            # Find the main product image (woocommerce-main-image or large wp-content image)
            imgs = re.findall(r'https://gutstertools\.com/wp-content/uploads/[^"\'\s]+\.(?:png|jpg|jpeg|webp)', p_html, re.I)
            clean_imgs = [img for img in imgs if not any(dim in img for dim in ['-100x', '-150x', '-300x', '-1x1', 'logo'])]
            if clean_imgs:
                main_img = clean_imgs[0]
                ext = main_img.split('.')[-1]
                target_file = f'd:/Guster website/assets/{name}_live.{ext}'
                download_file(main_img, target_file)
                print(f"Saved {name} -> {target_file}")
    except Exception as e:
        print(f"Failed {name}: {e}")
