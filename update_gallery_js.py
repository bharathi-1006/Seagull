import re

with open('js/gallery.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update filter logic to add/remove 'post-view'
filter_logic_old = '''      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');

      // Filter items with animation'''

filter_logic_new = '''      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');
      
      const galleryMasonry = document.querySelector('.gallery-masonry');
      if (filter === 'all') {
        galleryMasonry.classList.remove('post-view');
      } else {
        galleryMasonry.classList.add('post-view');
      }

      // Filter items with animation'''

js = js.replace(filter_logic_old, filter_logic_new)

# 2. Update Lightbox references
lightbox_refs_old = '''  const lightboxNext = lightbox.querySelector('.lightbox-next');
  const lightboxBackdrop = lightbox.querySelector('.lightbox-backdrop');

  let currentIndex = 0;'''

lightbox_refs_new = '''  const lightboxNext = lightbox.querySelector('.lightbox-next');
  const lightboxBackdrop = lightbox.querySelector('.lightbox-backdrop');
  const lightboxTitle = document.getElementById('lightbox-title');
  const lightboxDesc = document.getElementById('lightbox-desc');

  let currentIndex = 0;'''

js = js.replace(lightbox_refs_old, lightbox_refs_new)

# 3. Update Lightbox opening logic (openLightbox)
open_lightbox_old = '''    lightboxImg.src = img.src;
    lightboxImg.alt = img.alt;
    lightboxCounter.textContent = `${currentIndex + 1} / ${visibleItems.length}`;

    lightbox.classList.add('active');'''

open_lightbox_new = '''    lightboxImg.src = img.src;
    lightboxImg.alt = img.alt;
    
    // Extract title and description
    const postContent = item.querySelector('.gallery-post-content');
    if (postContent) {
      const h3 = postContent.querySelector('h3');
      const p = postContent.querySelector('p');
      lightboxTitle.textContent = h3 ? h3.textContent : img.alt;
      lightboxDesc.textContent = p ? p.textContent : '';
    } else {
      lightboxTitle.textContent = img.alt;
      lightboxDesc.textContent = '';
    }
    
    lightboxCounter.textContent = `${currentIndex + 1} / ${visibleItems.length}`;
    
    // Reset zoom state
    lightboxImg.classList.remove('zoomed');

    lightbox.classList.add('active');'''

js = js.replace(open_lightbox_old, open_lightbox_new)

# 4. Update Lightbox next/prev animation logic (updateLightboxImage)
update_image_old = '''      lightboxImg.src = img.src;
      lightboxImg.alt = img.alt;
      lightboxCounter.textContent = `${currentIndex + 1} / ${visibleItems.length}`;

      lightboxImg.style.opacity = '1';'''

update_image_new = '''      lightboxImg.src = img.src;
      lightboxImg.alt = img.alt;
      
      const postContent = item.querySelector('.gallery-post-content');
      if (postContent) {
        const h3 = postContent.querySelector('h3');
        const p = postContent.querySelector('p');
        lightboxTitle.textContent = h3 ? h3.textContent : img.alt;
        lightboxDesc.textContent = p ? p.textContent : '';
      } else {
        lightboxTitle.textContent = img.alt;
        lightboxDesc.textContent = '';
      }
      
      lightboxCounter.textContent = `${currentIndex + 1} / ${visibleItems.length}`;
      lightboxImg.classList.remove('zoomed');

      lightboxImg.style.opacity = '1';'''

js = js.replace(update_image_old, update_image_new)

# 5. Add tap-to-zoom logic
zoom_logic = '''
  // Tap-to-zoom logic
  lightboxImg.addEventListener('click', (e) => {
    e.stopPropagation();
    lightboxImg.classList.toggle('zoomed');
  });
'''

# Append before the touch swipe support
js = js.replace('// Touch swipe support for mobile', zoom_logic + '\n  // Touch swipe support for mobile')

with open('js/gallery.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("gallery.js updated successfully!")
