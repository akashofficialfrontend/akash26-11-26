import re
from bs4 import BeautifulSoup

with open('d:/Guster website/categories_dump.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's search for phone numbers, addresses, contact details
# Look for text near "Contact" or in footer
footer_match = re.search(r'<footer[^>]*>(.*?)</footer>', html, re.DOTALL | re.I)
if footer_match:
    f_html = footer_match.group(1)
    # clean tags
    clean_f = re.sub(r'<script[^>]*>.*?</script>', '', f_html, flags=re.DOTALL | re.I)
    clean_f = re.sub(r'<style[^>]*>.*?</style>', '', clean_f, flags=re.DOTALL | re.I)
    lines = [re.sub(r'<[^>]+>', ' ', line).strip() for line in clean_f.split('\n')]
    clean_lines = [l for l in lines if l and len(l) > 2]
    print("=== FOOTER TEXT LINES ===")
    for l in clean_lines[:60]:
        print(" ", l)

# Also let's check https://gutstertools.com/contact-gutster-tools-where-to-buy-construction-tools/
