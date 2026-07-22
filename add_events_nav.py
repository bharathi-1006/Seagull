import glob
import re

html_files = glob.glob('*.html')

for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update Desktop Nav
    desktop_pattern = r'(<a href="gallery\.html" class="nav-link">Gallery</a>)'
    desktop_replacement = r'\1\n        <a href="events.html" class="nav-link">Events</a>'
    
    # Update Mobile Nav
    # We can use the same regex since they use the exact same string
    
    new_content = re.sub(desktop_pattern, desktop_replacement, content)
        
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated nav in {file_path}")

print("Nav update complete.")
