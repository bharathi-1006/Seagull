import os
import re

# 1. Update global.css text-gradient
try:
    with open('css/global.css', 'r', encoding='utf-8') as f:
        css_content = f.read()
    
    # Add gold gradient and update text-gradient class
    new_gradient = """  --gradient-gold: linear-gradient(135deg, #FFD166 0%, #FF9F1C 100%);
  --gradient-primary:"""
    
    css_content = css_content.replace("--gradient-primary:", new_gradient, 1)
    
    # Replace background: var(--gradient-primary); in .text-gradient
    css_content = re.sub(r'(\.text-gradient\s*\{\s*background:\s*)var\(--gradient-primary\)', r'\1var(--gradient-gold)', css_content)
    
    with open('css/global.css', 'w', encoding='utf-8') as f:
        f.write(css_content)
    print("Updated global.css to use shimmering gold for text-gradient")
except Exception as e:
    print("Error updating css:", e)

# 2. Fix the remaining arrow characters
html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Replace right arrows in buttons
        content = re.sub(r'â†’', '<i class="ph-bold ph-arrow-right"></i>', content)
        # Handle cases where PowerShell might have replaced it with a weird string
        content = re.sub(r'>\s*\+\'\s*<', '><i class="ph-bold ph-arrow-right"></i><', content)
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed arrows in {file}")
    except Exception as e:
        print(f"Error processing {file}: {e}")
