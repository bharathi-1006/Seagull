import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Just completely remove dY' if it exists.
        content = re.sub(r'>\s*dY[^\s<]*\s*<', '><i class="ph-fill ph-check"></i><', content)

        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Error processing {file}: {e}")
