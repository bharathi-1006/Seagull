import re

with open('gallery.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Gallery Items
items_data = [
    ("Teacher with children at empathy board", "A beautiful moment in our classroom where educators guide children through expressing their emotions using our interactive empathy board. It's a key part of our morning routine that fosters emotional intelligence and peer connection."),
    ("Group of children hugging", "True inclusion means celebrating friendship! Here, our students share a spontaneous group hug, showcasing the strong bonds and social skills they develop in our nurturing environment."),
    ("Nurturing empathy banner", "Our 'Nurturing Empathy' initiative sits at the core of our curriculum. We believe that emotional support is just as important as functional academics, helping every child feel valued and understood."),
    ("Father helping son with craft", "Family involvement is crucial. During our joint therapy sessions, parents actively participate in activities, learning techniques they can bring home to support their child's continuous development."),
    ("Caregiver with child", "One-on-one attention ensures that every child's specific therapeutic needs are met with patience and care. Our dedicated staff work tirelessly to build trust and encourage progress at the child's own pace."),
    ("Mother-daughter counseling", "Our family counseling sessions provide a safe, supportive space for parents and children to communicate. We empower families with strategies to overcome daily challenges together."),
    ("Family hugging child in celebration", "Every milestone, no matter how small, is a reason to celebrate! The joy on our students' faces when they achieve their goals is what drives the entire DOLPHIN team."),
    ("Two children hugging with joy", "Friendships blossom beautifully at DOLPHIN. Social interaction and peer support are highly encouraged, leading to heartwarming moments of pure joy and connection."),
    ("Children playing together at sports day", "Physical activity is adapted to ensure everyone can participate. Our sports days are filled with laughter, teamwork, and an incredible display of determination from all our students."),
    ("Child in wheelchair laughing during activity", "Accessibility means everyone gets to play! Adaptive sports and inclusive activities guarantee that physical limitations never stand in the way of having a great time."),
    ("Empathy event banner at school", "Our community events bring everyone together to raise awareness and celebrate neurodiversity. These events are integral for fostering a broader understanding within society."),
    ("Children comforting each other at event", "The empathy our students learn in the classroom translates beautifully into their interactions. Seeing them naturally comfort and support one another is our greatest achievement."),
    ("Student achievement celebration", "At our achievement showcases, students proudly present their progress. These moments build immense self-esteem and give parents a wonderful opportunity to see their child shine."),
    ("Students learning together at achievement showcase", "Collaborative learning helps students understand teamwork and shared success. Watching them tackle projects together proves that a supportive environment unlocks incredible potential.")
]

# We will iterate over the matches of <div class="gallery-item" ...> ... </div>
# Since regex for HTML is tricky, we'll use a specific split/replace pattern.

chunks = html.split('<div class="gallery-item"')
new_html = chunks[0]

item_index = 0
for chunk in chunks[1:]:
    # Find where the gallery-overlay ends
    overlay_end_index = chunk.find('</div>\n        </div>')
    if overlay_end_index == -1:
        overlay_end_index = chunk.find('</div>\n\n        <div')
    
    # Let's use regex to find the end of the .gallery-overlay div specifically
    match = re.search(r'(<div class="gallery-overlay">.*?</div>\n)', chunk, re.DOTALL)
    if match and item_index < len(items_data):
        title, desc = items_data[item_index]
        post_content = f'''          <div class="gallery-post-content">
            <h3>{title}</h3>
            <p>{desc}</p>
          </div>
'''
        # Insert post_content right after the overlay
        insertion_point = match.end()
        chunk = chunk[:insertion_point] + post_content + chunk[insertion_point:]
        item_index += 1
    
    new_html += '<div class="gallery-item"' + chunk

# 2. Update Lightbox Structure
lightbox_old = '''  <!-- ════════════════════════════════════════════════════ LIGHTBOX ════════════════════════════════════════════════════ -->
  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image lightbox" aria-hidden="true">
    <div class="lightbox-backdrop"></div>
    <button class="lightbox-close" aria-label="Close lightbox">&times;</button>
    <button class="lightbox-prev" aria-label="Previous image">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
    </button>
    <button class="lightbox-next" aria-label="Next image">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
    </button>
    <div class="lightbox-content">
      <img class="lightbox-image" src="" alt="" id="lightbox-img">
    </div>
    <div class="lightbox-counter" id="lightbox-counter" aria-live="polite"></div>
  </div>'''

lightbox_new = '''  <!-- ════════════════════════════════════════════════════ LIGHTBOX ════════════════════════════════════════════════════ -->
  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image lightbox" aria-hidden="true">
    <div class="lightbox-backdrop"></div>
    <button class="lightbox-close" aria-label="Close lightbox">&times;</button>
    <button class="lightbox-prev" aria-label="Previous image">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
    </button>
    <button class="lightbox-next" aria-label="Next image">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
    </button>
    
    <div class="lightbox-scroll-wrapper">
      <div class="lightbox-content">
        <div class="lightbox-image-container">
          <img class="lightbox-image" src="" alt="" id="lightbox-img">
          <div class="zoom-hint"><i class="ph-bold ph-magnifying-glass-plus"></i> Tap to Zoom</div>
        </div>
        <div class="lightbox-post-content" id="lightbox-post-content">
          <h3 id="lightbox-title"></h3>
          <p id="lightbox-desc"></p>
        </div>
      </div>
    </div>
    
    <div class="lightbox-counter" id="lightbox-counter" aria-live="polite"></div>
  </div>'''

# We need to use regex or string replace to swap the lightbox.
# Since the exact formatting might differ slightly (like utf-8 box drawing characters), let's just replace the core part.

core_old = '''    <div class="lightbox-content">
      <img class="lightbox-image" src="" alt="" id="lightbox-img">
    </div>'''

core_new = '''    <div class="lightbox-scroll-wrapper">
      <div class="lightbox-content">
        <div class="lightbox-image-container">
          <img class="lightbox-image" src="" alt="" id="lightbox-img">
          <div class="zoom-hint"><i class="ph-bold ph-magnifying-glass-plus"></i> Tap to Zoom</div>
        </div>
        <div class="lightbox-post-content" id="lightbox-post-content">
          <h3 id="lightbox-title"></h3>
          <p id="lightbox-desc"></p>
        </div>
      </div>
    </div>'''

new_html = new_html.replace(core_old, core_new)

with open('gallery.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("gallery.html updated successfully!")
