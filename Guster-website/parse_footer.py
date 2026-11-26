import re

with open('footer_dump.html', 'r', encoding='utf-8', errors='ignore') as f:
    html = f.read()

# Extract links
links = re.findall(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.DOTALL | re.IGNORECASE)
print('--- LINKS IN FOOTER ---')
for href, inner in links:
    clean_txt = re.sub(r'<[^>]+>', ' ', inner).strip()
    if href and not href.startswith('javascript:'):
        print(f'{clean_txt} -> {href}')

# Find social links
print('\n--- SOCIAL LINKS ---')
socials = re.findall(r'href=["\'](https?://[^"\']*(?:facebook|instagram|youtube|linkedin|twitter)[^"\']*)["\']', html, re.IGNORECASE)
for s in set(socials):
    print(s)

# Look for address, phone, contact
print('\n--- CONTACT & ADDRESS BLOCKS ---')
# Let's search for blocks containing Main Office or Warehouse
blocks = re.findall(r'<(?:div|p|li)[^>]*>(.*?Main Office.*?)</(?:div|p|li)>', html, re.DOTALL | re.IGNORECASE)
for b in blocks[:5]:
    print('Block:', re.sub(r'<[^>]+>', ' ', b).strip())

# Check contact page link or info
contact_matches = re.findall(r'href=["\']([^"\']*contact[^"\']*)["\']', html, re.IGNORECASE)
print('\n--- CONTACT LINKS ---')
for c in set(contact_matches):
    print(c)
