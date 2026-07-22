import re

# Update JS logic
with open('js/gallery.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. We need to distinguish between clicks in Grid View vs Post View.
# Currently, item click does this:
click_logic_old = '''    item.addEventListener('click', () => {
      visibleItems = getVisibleItems();
      const index = visibleItems.indexOf(item);
      if (index !== -1) {
        openLightbox(index);
      }
    });'''

click_logic_new = '''    item.addEventListener('click', (e) => {
      const galleryMasonry = document.querySelector('.gallery-masonry');
      
      // If we are in Grid View, switch to Post View and scroll to the item
      if (!galleryMasonry.classList.contains('post-view')) {
        // Find the category of the clicked item
        const category = item.dataset.category;
        
        // Find the corresponding filter button and click it to switch to that category's post view
        const filterBtn = document.querySelector(`.filter-btn[data-filter="${category}"]`);
        if (filterBtn) {
          filterBtn.click(); // This switches to post-view and filters the items
        } else {
           // Fallback if no filter button exists
           galleryMasonry.classList.add('post-view');
        }
        
        // Wait a tiny bit for the layout to change, then scroll to the item
        setTimeout(() => {
          const y = item.getBoundingClientRect().top + window.scrollY - 100;
          window.scrollTo({ top: y, behavior: 'smooth' });
        }, 100);
        
      } else {
        // If we are ALREADY in Post View, clicking the image opens the lightbox zoom
        // Check if the click was actually on the image
        if (e.target.tagName.toLowerCase() === 'img') {
          visibleItems = getVisibleItems();
          const index = visibleItems.indexOf(item);
          if (index !== -1) {
            openLightbox(index);
          }
        }
      }
    });'''

js = js.replace(click_logic_old, click_logic_new)

with open('js/gallery.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Updated JS logic")

# Update CSS logic
with open('css/gallery.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Make posts smaller
css = css.replace('max-width: 800px;', 'max-width: 600px;')

# Make sure images in post view look clickable
img_css_old = '''.gallery-masonry.post-view .gallery-item img {
  border-radius: var(--radius-xl) var(--radius-xl) 0 0;
  transform: none !important; /* Disable hover scale in post view */
}'''

img_css_new = '''.gallery-masonry.post-view .gallery-item img {
  border-radius: var(--radius-xl) var(--radius-xl) 0 0;
  transform: none !important; /* Disable hover scale in post view */
  cursor: zoom-in;
}'''

css = css.replace(img_css_old, img_css_new)

with open('css/gallery.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated CSS logic")
