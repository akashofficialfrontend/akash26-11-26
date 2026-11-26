import re

with open('categories_dump.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

mailtos = re.findall(r'mailto:([^\'">\s]+)', text)
tels = re.findall(r'tel:([^\'">\s]+)', text)
print('Mailtos:', set(mailtos))
print('Tels:', set(tels))
