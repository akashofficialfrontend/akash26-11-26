import urllib.request
import re

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

url = 'https://gutstertools.com/categories/'
try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        with open('d:/Guster website/categories_dump.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Categories page fetched, size:", len(html))
        
        # Look for footer or contact details
        footer_match = re.search(r'<footer[^>]*>(.*?)</footer>', html, re.DOTALL | re.I)
        if footer_match:
            print("--- Footer HTML ---")
            print(footer_match.group(1)[:1500])
        else:
            print("No <footer> tag found, searching for phone/email/social...")
            
        # Social media links
        social = re.findall(r'href=["\'](https?://(?:www\.)?(?:facebook|instagram|youtube|linkedin|twitter|x\.com)[^"\']*)["\']', html, re.I)
        print("Social Links found:", list(set(social)))
        
        # Emails
        emails = re.findall(r'mailto:([^"\'>\s]+)', html, re.I)
        print("Emails found:", list(set(emails)))
        
        # Phones
        phones = re.findall(r'tel:([^"\'>\s]+)', html, re.I)
        print("Phones found:", list(set(phones)))
        
        # Addresses or text in footer
        texts = re.findall(r'<p[^>]*>(.*?)</p>', html, re.DOTALL | re.I)
        for t in texts[-10:]:
            clean = re.sub(r'<[^>]+>', ' ', t).strip()
            if any(k in clean.lower() for k in ['phone', 'email', 'contact', 'address', 'suite', 'road', 'st', 'ave', 'hours', 'copyright', 'gutster']):
                print("Text snippet:", clean)
except Exception as e:
    print("Error:", e)
