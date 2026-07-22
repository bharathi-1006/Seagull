import re

with open('centers.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Building Skills for Life
# Pre-Vocational Training
content = re.sub(
    r'(<h3>Pre-Vocational Training.*?<div class="curriculum-card__icon icon-box">)<i class="ph-fill ph-book-open"></i>',
    r'\1<i class="ph-fill ph-briefcase"></i>',
    content, flags=re.DOTALL
)
# We can do this more reliably by replacing based on the <h3> text that FOLLOWS the icon.
# Wait, the <h3> comes AFTER the icon.
# Structure: <div class="curriculum-card__icon icon-box"><i class="ph-fill ph-book-open"></i></div>\s*<h3>Pre-Vocational Training</h3>

replacements = [
    (r'<i class="ph-fill ph-book-open"></i></div>\s*<h3>Pre-Vocational Training</h3>', 
     r'<i class="ph-fill ph-toolbox"></i></div>\n            <h3>Pre-Vocational Training</h3>'),
    (r'<i class="ph-fill ph-book-open"></i></div>\s*<h3>Daily Living Skills</h3>', 
     r'<i class="ph-fill ph-house"></i></div>\n            <h3>Daily Living Skills</h3>'),
    (r'<i class="ph-fill ph-book-open"></i></div>\s*<h3>Multi-Sensory Stimulation</h3>', 
     r'<i class="ph-fill ph-sparkle"></i></div>\n            <h3>Multi-Sensory Stimulation</h3>'),
    (r'<i class="ph-fill ph-book-open"></i></div>\s*<h3>Parental Counseling &amp; Training</h3>', 
     r'<i class="ph-fill ph-users-three"></i></div>\n            <h3>Parental Counseling &amp; Training</h3>'),
     
    # 2. Co-Curricular Activities
    (r'<i class="ph-fill ph-leaf"></i></span>\s*<h4>Concept Day Celebrations</h4>',
     r'<i class="ph-fill ph-confetti"></i></span>\n          <h4>Concept Day Celebrations</h4>'),
    (r'<i class="ph-fill ph-music-note"></i></span>\s*<h4>Exploratory Visits</h4>',
     r'<i class="ph-fill ph-bus"></i></span>\n          <h4>Exploratory Visits</h4>'),
    (r'<i class="ph-fill ph-music-notes"></i></span>\s*<h4>Parent-to-Parent Counseling</h4>',
     r'<i class="ph-fill ph-chats-circle"></i></span>\n          <h4>Parent-to-Parent Counseling</h4>'),
    (r'<i class="ph-fill ph-palette"></i></span>\s*<h4>Water, Music &amp; Sand Therapy</h4>',
     r'<i class="ph-fill ph-drop"></i></span>\n          <h4>Water, Music &amp; Sand Therapy</h4>'),
    (r'<i class="ph-fill ph-music-note"></i></span>\s*<h4>Monthly Parent-Teacher Meets</h4>',
     r'<i class="ph-fill ph-handshake"></i></span>\n          <h4>Monthly Parent-Teacher Meets</h4>'),
    (r'<i class="ph-fill ph-basketball"></i></span>\s*<h4>Quarterly Parental Training</h4>',
     r'<i class="ph-fill ph-chalkboard-teacher"></i></span>\n          <h4>Quarterly Parental Training</h4>'),
    (r'<i class="ph-fill ph-leaf"></i></span>\s*<h4>Workshops &amp; Seminars</h4>',
     r'<i class="ph-fill ph-projector-screen-chart"></i></span>\n          <h4>Workshops &amp; Seminars</h4>'),
    (r'<i class="ph-fill ph-music-note"></i></span>\s*<h4>Exposure for Parents</h4>',
     r'<i class="ph-fill ph-binoculars"></i></span>\n          <h4>Exposure for Parents</h4>'),
    (r'<i class="ph-fill ph-music-notes"></i></span>\s*<h4>Sibling Training</h4>',
     r'<i class="ph-fill ph-heart"></i></span>\n          <h4>Sibling Training</h4>'),
    (r'<i class="ph-fill ph-palette"></i></span>\s*<h4>Extra-Curricular Training</h4>',
     r'<i class="ph-fill ph-star"></i></span>\n          <h4>Extra-Curricular Training</h4>')
    # Sports Practices is already basketball, which is fine
]

for old, new in replacements:
    content = re.sub(old, new, content)

with open('centers.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Icons replaced!")
