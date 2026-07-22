import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Fix specific known bad sequences
        content = content.replace('âœ‰ï¸', '<i class="ph-fill ph-envelope"></i>')
        content = content.replace('ðŸ“ ', '<i class="ph-fill ph-map-pin"></i>')
        content = content.replace('dY\'', '<i class="ph-fill ph-check"></i>')
        
        # Replace any remaining icon box or span contents that have junk (any non-ascii or dY)
        def replace_junk(match):
            inner = match.group(2)
            if 'dY' in inner or 'ð' in inner or 'â' in inner or '' in inner:
                return f"{match.group(1)}<i class='ph-fill ph-star'></i>{match.group(3)}"
            return match.group(0)

        # <div class="icon-box...">junk</div>
        content = re.sub(r'(<div class="icon-box[^>]*>\s*)(.*?)(\s*</div>)', replace_junk, content, flags=re.DOTALL)
        
        # <span aria-hidden="true">junk</span>
        content = re.sub(r'(<span aria-hidden="true">\s*)(.*?)(\s*</span>)', replace_junk, content, flags=re.DOTALL)
        
        # <span class="timing-card__emoji">junk</span>
        content = re.sub(r'(<span class="timing-card__emoji">\s*)(.*?)(\s*</span>)', replace_junk, content, flags=re.DOTALL)
        
        # <div class="campus-feature__icon">junk</div>
        content = re.sub(r'(<div class="campus-feature__icon">\s*)(.*?)(\s*</div>)', replace_junk, content, flags=re.DOTALL)
        
        # <span class="login-tab__icon">junk</span>
        content = re.sub(r'(<span class="login-tab__icon">\s*)(.*?)(\s*</span>)', replace_junk, content, flags=re.DOTALL)
        
        # Clean up stray 'Monâ€“Sat' and '9AM â€“ 5PM'
        content = content.replace('â€“', '–')
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"Cleaned up {file}")
    except Exception as e:
        print(f"Error processing {file}: {e}")
