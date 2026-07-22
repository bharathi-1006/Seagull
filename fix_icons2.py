import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # 1. Nav and Footer Logo Icons
        content = re.sub(r'<div class="nav-logo-icon">.*?</div>', r'<div class="nav-logo-icon"><i class="ph-fill ph-bird"></i></div>', content, flags=re.DOTALL)
        content = re.sub(r'<div class="footer-logo-icon">.*?</div>', r'<div class="footer-logo-icon"><i class="ph-fill ph-bird"></i></div>', content, flags=re.DOTALL)
        
        # 2. Phone and Location in Footer / Connect
        # e.g., <li><a href="tel:+911234567890">dY"z +91 123 456 7890</a></li>
        content = re.sub(r'>[^<>]*\+91 123 456 7890<', r'><i class="ph-fill ph-phone"></i> +91 123 456 7890<', content)
        # e.g., <li>dY"? Thillai Nagar, Thiruchirapalli, Tamil Nadu</li>
        content = re.sub(r'>[^<>]*Thillai Nagar, Thiruchirapalli, Tamil Nadu<', r'><i class="ph-fill ph-map-pin"></i> Thillai Nagar, Thiruchirapalli, Tamil Nadu<', content)
        content = re.sub(r'>[^<>]*123 Education Lane, City<', r'><i class="ph-fill ph-map-pin"></i> 123 Education Lane, City<', content)
        
        # Connect page specific
        content = re.sub(r'<span aria-hidden="true">.*?</span>\s*<h3>Call Us</h3>', r'<span aria-hidden="true"><i class="ph-fill ph-phone"></i></span>\n                <h3>Call Us</h3>', content, flags=re.DOTALL)
        content = re.sub(r'<span aria-hidden="true">.*?</span>\s*<h3>Visit Us</h3>', r'<span aria-hidden="true"><i class="ph-fill ph-map-pin"></i></span>\n                <h3>Visit Us</h3>', content, flags=re.DOTALL)
        
        # WhatsApp button
        content = re.sub(r'>[^<>]*WhatsApp Us<', r'><i class="ph-fill ph-whatsapp-logo"></i> WhatsApp Us<', content)
        content = re.sub(r'>[^<>]*Call Us Now<', r'><i class="ph-fill ph-phone"></i> Call Us Now<', content)

        # 3. Centers.html elements
        content = re.sub(r'<div class="admission-step__icon">.*?</div>', r'<div class="admission-step__icon"><i class="ph-fill ph-check-circle"></i></div>', content, flags=re.DOTALL)
        content = re.sub(r'<span class="timing-card__emoji">.*?</span>', r'<span class="timing-card__emoji"><i class="ph-fill ph-clock"></i></span>', content, flags=re.DOTALL)
        content = re.sub(r'<div class="vacation-highlight__icon">.*?</div>', r'<div class="vacation-highlight__icon"><i class="ph-fill ph-sun"></i></div>', content, flags=re.DOTALL)
        
        # Vacation tags
        content = re.sub(r'<span class="vacation-tag">.*?Excursions</span>', r'<span class="vacation-tag"><i class="ph-fill ph-bus"></i> Excursions</span>', content, flags=re.DOTALL)
        content = re.sub(r'<span class="vacation-tag">.*?Day Camps</span>', r'<span class="vacation-tag"><i class="ph-fill ph-tent"></i> Day Camps</span>', content, flags=re.DOTALL)
        content = re.sub(r'<span class="vacation-tag">.*?Workshops</span>', r'<span class="vacation-tag"><i class="ph-fill ph-chalkboard-teacher"></i> Workshops</span>', content, flags=re.DOTALL)
        content = re.sub(r'<span class="vacation-tag">.*?Talent Shows</span>', r'<span class="vacation-tag"><i class="ph-fill ph-star"></i> Talent Shows</span>', content, flags=re.DOTALL)
        content = re.sub(r'<span class="vacation-tag">.*?Family Events</span>', r'<span class="vacation-tag"><i class="ph-fill ph-users"></i> Family Events</span>', content, flags=re.DOTALL)

        # Curriculum card icons
        content = re.sub(r'<div class="curriculum-card__icon[^>]*>.*?</div>', r'<div class="curriculum-card__icon icon-box"><i class="ph-fill ph-book-open"></i></div>', content, flags=re.DOTALL)
        
        # Cocurricular emojis
        content = re.sub(r'<span class="cocurricular-card__emoji">.*?</span>', r'<span class="cocurricular-card__emoji"><i class="ph-fill ph-star"></i></span>', content, flags=re.DOTALL)

        # 4. Index.html counters
        content = re.sub(r'<span class="counter-item__icon"[^>]*>.*?</span>', r'<span class="counter-item__icon" aria-hidden="true"><i class="ph-fill ph-check-circle"></i></span>', content, flags=re.DOTALL)

        # 5. Login tabs
        content = re.sub(r'<span class="login-tab__icon">.*?</span>', r'<span class="login-tab__icon"><i class="ph-fill ph-user"></i></span>', content, flags=re.DOTALL)
        
        # 6. Any stray dY or dZ gibberish
        content = re.sub(r'dY[^<>\s]*', '', content)
        content = re.sub(r'dZ[^<>\s]*', '', content)

        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"Fixed all remaining icons in {file}")
    except Exception as e:
        print(f"Error processing {file}: {e}")
