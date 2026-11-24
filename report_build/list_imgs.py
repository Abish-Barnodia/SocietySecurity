import re

with open('chat_page.html', 'r', encoding='utf-8', errors='ignore') as f:
    html = f.read()

# find all images with context
matches = re.findall(r'https?://[^\s"\'<>]+\.(?:png|jpg|jpeg)', html)
for m in set(matches):
    print(m)
