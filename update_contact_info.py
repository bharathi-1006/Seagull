import glob
import os
import re

# Data to replace
replacements = {
    # Phones
    r'\+91 123 456 7890': '+91 - 94434 23800 | +91 - 93671 67676',
    r'tel:\+911234567890': 'tel:+919443423800',
    r'https://wa.me/911234567890': 'https://wa.me/919443423800',
    
    # Emails
    r'info@dolphinschool\.org': 'acetrichyy@gmail.com',
    r'mailto:info@dolphinschool\.org': 'mailto:acetrichyy@gmail.com',
    
    # Addresses
    r'123 Education Lane, City': '11, Ram Nagar, 7th Cross, Thiilai Nagar, Thiruchirapalli, Tamilnadu, INDIA',
    r'123 Education Lane, Sunshine City, State 400001': '11, Ram Nagar, 7th Cross, Thiilai Nagar, Thiruchirapalli, Tamilnadu, INDIA',
}

html_files = glob.glob('*.html')

for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for old, new in replacements.items():
        new_content = re.sub(old, new, new_content)
        
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")

print("Replacement complete.")
