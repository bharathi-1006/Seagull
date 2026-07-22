import re

with open('centers.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We need to completely remove the <section class="stats-bar"> up to its closing </section>
content = re.sub(r'<!--[^>]*8\. QUICK STATS BAR[^>]*-->\s*', '', content)
content = re.sub(r'<section class="stats-bar">.*?</section>', '', content, flags=re.DOTALL)

# Let's also remove any stranded fragments just in case the multi_replace tool mangled it
content = re.sub(r'<div class="stats-bar__divider"></div>\s*', '', content)
content = re.sub(r'<div class="stats-bar__item reveal">.*?</div>\s*', '', content, flags=re.DOTALL)
content = re.sub(r'<div class="stats-bar__inner">.*?</div>\s*', '', content, flags=re.DOTALL)

with open('centers.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Stats bar completely removed")
