import re

with open('js/gallery.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace the click logic back to the grid vs post logic
old_block = '''    item.addEventListener('click', (e) => {
      // Clicking any item in any view opens the lightbox post view
      visibleItems = getVisibleItems();
      const index = visibleItems.indexOf(item);
      if (index !== -1) {
        openLightbox(index);
      }
    });'''

new_block = '''    item.addEventListener('click', (e) => {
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
        
        // Wait for the fade-out animation (350ms) to finish before calculating the new scroll position
        setTimeout(() => {
          const y = item.getBoundingClientRect().top + window.scrollY - 100;
          window.scrollTo({ top: y, behavior: 'smooth' });
        }, 400);
        
      } else {
        // If we are ALREADY in Post View, clicking ANYWHERE on the post opens the lightbox zoom
        visibleItems = getVisibleItems();
        const index = visibleItems.indexOf(item);
        if (index !== -1) {
          openLightbox(index);
        }
      }
    });'''

if old_block in js:
    js = js.replace(old_block, new_block)
else:
    print("WARNING: Could not find old click block")

with open('js/gallery.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("gallery.js click logic reverted")
