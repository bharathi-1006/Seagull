import re

with open('centers.html', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Replace whatever mangled text is inside timing-card__clock
content = re.sub(
    r'<div class="timing-card__clock">.*?</div>',
    r'<div class="timing-card__clock"><i class="ph-bold ph-hourglass-medium"></i></div>',
    content,
    flags=re.DOTALL
)

with open('centers.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed centers.html timing clocks")
