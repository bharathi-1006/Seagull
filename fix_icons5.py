import os
import re

# 1. Fix about.html (remove testimonials section)
try:
    with open('about.html', 'r', encoding='utf-8') as f:
        about_content = f.read()
    # Remove testimonials section. Use DOTALL to match across newlines
    about_content = re.sub(r'<section class="testimonials-section">.*?</section>', '', about_content, flags=re.DOTALL)
    with open('about.html', 'w', encoding='utf-8') as f:
        f.write(about_content)
    print("Removed testimonials from about.html")
except Exception as e:
    print(f"Error on about.html: {e}")

# 2. Fix services.html contextually
service_mapping = {
    "Special Education": "ph-student",
    "Speech Therapy": "ph-speaker-hifi",
    "Occupational Therapy": "ph-puzzle-piece",
    "Physiotherapy": "ph-person-simple-run",
    "Behavioral Therapy": "ph-brain",
    "Parent Counseling": "ph-users-three",
    "Vocational Training": "ph-briefcase",
    "Life Skills": "ph-plant"
}

try:
    with open('services.html', 'r', encoding='utf-8') as f:
        services_content = f.read()
    
    for title, icon in service_mapping.items():
        # Match <i class="ph-fill ph-star"></i> ... <h3>Title</h3>
        pattern = rf"(<i class=['\"]ph-fill ph-star['\"]></i>)(.*?)(<h3[^>]*>{title})"
        services_content = re.sub(pattern, rf'<i class="ph-fill {icon}"></i>\2\3', services_content, flags=re.DOTALL | re.IGNORECASE)
    
    with open('services.html', 'w', encoding='utf-8') as f:
        f.write(services_content)
    print("Fixed icons in services.html")
except Exception as e:
    print(f"Error on services.html: {e}")

# 3. Fix centers.html contextually
center_mapping = {
    "Spacious Classrooms": "ph-chalkboard-teacher",
    "Accessible": "ph-wheelchair",
    "Safe Play Area": "ph-tennis-ball",
    "Medical Support": "ph-first-aid",
    "Yoga": "ph-leaf",
    "Music": "ph-music-note",
    "Dance": "ph-music-notes",
    "Art": "ph-palette",
    "Sports": "ph-basketball",
    "Gardening": "ph-plant",
    "Cooking": "ph-cooking-pot",
    "Computer": "ph-desktop",
    "Field Trips": "ph-bus",
    "Sensory Play": "ph-puzzle-piece",
    "Early Intervention": "ph-clock",
    "Regular School": "ph-clock",
    "Therapy Sessions": "ph-clock"
}

try:
    with open('centers.html', 'r', encoding='utf-8') as f:
        centers_content = f.read()
    
    # Timing cards have h3 above the star icon. We'll just replace the stars in timing cards with clock manually
    centers_content = re.sub(r'(<span class="timing-card__emoji">)\s*<i class=[\'"]ph-fill ph-star[\'"]></i>', r'\1<i class="ph-fill ph-clock"></i>', centers_content)
    
    # Cocurricular has text after the span.
    for text, icon in center_mapping.items():
        # Feature icon mapping (text follows icon usually inside h4)
        pattern_h4 = rf"(<i class=['\"]ph-fill ph-star['\"]></i>)(.*?)(<h4[^>]*>[^<]*{text})"
        centers_content = re.sub(pattern_h4, rf'<i class="ph-fill {icon}"></i>\2\3', centers_content, flags=re.DOTALL | re.IGNORECASE)
        
        # Cocurricular mapping (text follows the span)
        pattern_span = rf"(<span class=\"cocurricular-card__emoji\">\s*<i class=['\"]ph-fill ph-star['\"]></i>\s*</span>)(.*?)(<h3>[^<]*{text})"
        centers_content = re.sub(pattern_span, rf'<span class="cocurricular-card__emoji"><i class="ph-fill {icon}"></i></span>\2\3', centers_content, flags=re.DOTALL | re.IGNORECASE)

    with open('centers.html', 'w', encoding='utf-8') as f:
        f.write(centers_content)
    print("Fixed icons in centers.html")
except Exception as e:
    print(f"Error on centers.html: {e}")

