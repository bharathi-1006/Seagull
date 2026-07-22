import re

def fix_services():
    mapping = {
        "Special Education": "ph-student",
        "Speech Therapy": "ph-speaker-hifi",
        "Occupational Therapy": "ph-puzzle-piece",
        "Physiotherapy": "ph-person-simple-run",
        "Behavioral Therapy": "ph-brain",
        "Parent Counseling": "ph-users-three",
        "Vocational Training": "ph-briefcase",
        "Life Skills": "ph-plant",
        "Nutrition": "ph-apple-logo",
        "Additional": "ph-hands-clapping"
    }
    with open('services.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    for k, v in mapping.items():
        # Match <i class='ph-fill ph-star'></i> ... <h3>...Key...</h3>
        pattern = rf"(<i class=['\"]ph-fill ph-star['\"]></i>)(.*?</.*?)(<h3[^>]*>.*?{k}.*?</h3>)"
        content = re.sub(pattern, rf'<i class="ph-fill {v}"></i>\2\3', content, flags=re.DOTALL | re.IGNORECASE)
    
    # Header star
    content = content.replace("<span aria-hidden=\"true\"><i class='ph-fill ph-star'></i></span>", "<span aria-hidden=\"true\"><i class='ph-fill ph-check-circle'></i></span>")

    with open('services.html', 'w', encoding='utf-8') as f:
        f.write(content)

def fix_centers():
    mapping = {
        "Speech Therapy": "ph-speaker-hifi",
        "Yoga": "ph-leaf",
        "Music": "ph-music-note",
        "Dance": "ph-music-notes",
        "Art": "ph-palette",
        "Sports": "ph-basketball",
        "Gardening": "ph-plant",
        "Cooking": "ph-cooking-pot",
        "Computer": "ph-desktop",
        "Field Trips": "ph-bus",
        "Sensory Play": "ph-puzzle-piece"
    }
    with open('centers.html', 'r', encoding='utf-8') as f:
        content = f.read()
        
    for k, v in mapping.items():
        pattern = rf"(<i class=['\"]ph-fill ph-star['\"]></i>)(.*?)(<h3[^>]*>.*?{k}.*?</h3>|<h4[^>]*>.*?{k}.*?</h4>)"
        content = re.sub(pattern, rf'<i class="ph-fill {v}"></i>\2\3', content, flags=re.DOTALL | re.IGNORECASE)

    # Any remaining stars in cocurricular cards can just be assigned sequentially
    cocurricular_icons = ["ph-leaf", "ph-music-note", "ph-music-notes", "ph-palette", "ph-basketball", "ph-plant", "ph-cooking-pot", "ph-desktop", "ph-bus", "ph-puzzle-piece"]
    
    for icon in cocurricular_icons:
        content = content.replace('<i class="ph-fill ph-star"></i>', f'<i class="ph-fill {icon}"></i>', 1)
        
    # Catch any others with single quotes
    for icon in cocurricular_icons:
        content = content.replace("<i class='ph-fill ph-star'></i>", f'<i class="ph-fill {icon}"></i>', 1)
        
    # Clean up the rest
    content = content.replace("<i class='ph-fill ph-star'></i>", '<i class="ph-fill ph-check-circle"></i>')
    content = content.replace('<i class="ph-fill ph-star"></i>', '<i class="ph-fill ph-check-circle"></i>')

    with open('centers.html', 'w', encoding='utf-8') as f:
        f.write(content)

fix_services()
fix_centers()
