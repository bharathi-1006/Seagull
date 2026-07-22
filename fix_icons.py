import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# Common text fixes for mangled UTF-8 in Windows-1252
text_fixes = {
    'â€”': '—',
    '?"': '—',
    'â€™': "'",
    'â€œ': '"',
    'â€ ': '"',
    'ðŸŽ¯': '',
    'ðŸ‘©â€ ðŸ «': '',
    'ðŸ§ ': '',
    'ðŸ›¡ï¸ ': '',
    'ðŸŒ±': '',
    'ðŸ¤ ': '',
    'dY ': '',
    'dYZ"': '',
    'dY"<': ''
}

icon_mapping = {
    # index.html Why Us
    "Individualized Learning": '<i class="ph-fill ph-target"></i>',
    "Expert Educators": '<i class="ph-fill ph-chalkboard-teacher"></i>',
    "Therapy Support": '<i class="ph-fill ph-brain"></i>',
    "Safe Environment": '<i class="ph-fill ph-shield-check"></i>',
    "Life Skills Development": '<i class="ph-fill ph-plant"></i>',
    "Parent Partnership": '<i class="ph-fill ph-handshake"></i>',
    
    # about.html Why Us
    "Individual Care": '<i class="ph-fill ph-heart"></i>',
    "Montessori Play-Way": '<i class="ph-fill ph-palette"></i>',
    "Individualized Plans": '<i class="ph-fill ph-clipboard-text"></i>',
    
    # Vision & Mission
    "Our Vision": '<i class="ph-fill ph-eye"></i>',
    "Guiding Principles": '<i class="ph-fill ph-target"></i>',
}

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        # Clean up the previous <img class="graphic-icon"> placeholders
        content = re.sub(r'<img src="images/icons/[^"]+" class="graphic-icon" alt="[^"]+">', '', content)
            
        # Inject Phosphor Icons if not present
        if 'phosphor-icons' not in content:
            content = content.replace('</head>', '  <script src="https://unpkg.com/@phosphor-icons/web"></script>\n</head>')
            
        # Fix mangled text
        for mangled, fixed in text_fixes.items():
            content = content.replace(mangled, fixed)
            
        # Clear all icon divs of remaining junk
        content = re.sub(r'(<div class="icon-box[^>]*>)[^<]*(</div>)', r'\1<i class="ph-fill ph-star"></i>\2', content)
        content = re.sub(r'(<div class="why-card__icon">)[^<]*(</div>)', r'\1<i class="ph-fill ph-star"></i>\2', content)
        content = re.sub(r'(<div class="vm-icon">)[^<]*(</div>)', r'\1<i class="ph-fill ph-star"></i>\2', content)
        
        # Specific replacements based on following headings
        for key, icon_html in icon_mapping.items():
            pattern1 = rf'(<div class="icon-box[^>]*>).*?(</div>\s*<h3>{key})'
            content = re.sub(pattern1, rf'\1{icon_html}\2', content, flags=re.IGNORECASE)
            
            pattern2 = rf'(<div class="why-card__icon">).*?(</div>\s*<h4>{key})'
            content = re.sub(pattern2, rf'\1{icon_html}\2', content, flags=re.IGNORECASE)
            
            pattern3 = rf'(<div class="vm-icon">).*?(</div>\s*<h2>{key})'
            content = re.sub(pattern3, rf'\1{icon_html}\2', content, flags=re.IGNORECASE)
            
        # Social icons in footer
        content = re.sub(r'<a href="#" class="footer-social-link" aria-label="Facebook">[^<]*</a>', r'<a href="#" class="footer-social-link" aria-label="Facebook"><i class="ph-fill ph-facebook-logo"></i></a>', content)
        content = re.sub(r'<a href="#" class="footer-social-link" aria-label="Instagram">[^<]*</a>', r'<a href="#" class="footer-social-link" aria-label="Instagram"><i class="ph-fill ph-instagram-logo"></i></a>', content)
        content = re.sub(r'<a href="#" class="footer-social-link" aria-label="Twitter">[^<]*</a>', r'<a href="#" class="footer-social-link" aria-label="Twitter"><i class="ph-fill ph-twitter-logo"></i></a>', content)
        content = re.sub(r'<a href="#" class="footer-social-link" aria-label="YouTube">[^<]*</a>', r'<a href="#" class="footer-social-link" aria-label="YouTube"><i class="ph-fill ph-youtube-logo"></i></a>', content)

        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"Fixed {file}")
    except Exception as e:
        print(f"Error processing {file}: {e}")
