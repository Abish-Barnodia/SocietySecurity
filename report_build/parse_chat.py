import re
import json

with open('chat_page.html', 'r', encoding='utf-8', errors='ignore') as f:
    html = f.read()

print("HTML read, length:", len(html))

# Look for image URLs or base64
imgs = re.findall(r'https?://[^\s"\'<>]+\.(?:png|jpg|jpeg|svg)', html)
print("Found image URLs:", len(imgs))
for img in set(imgs):
    print(" -", img[:120])

# Look for file references or attachments
matches = re.findall(r'\"(file-[^\"]+)\"', html)
print("File IDs:", set(matches))
