/* ================================================================
   DOLPHIN School — GALLERY PAGE JAVASCRIPT (gallery.js)
   Category Filtering + Lightbox with dynamic rendering
   ================================================================ */

document.addEventListener('DOMContentLoaded', async () => {
  const galleryMasonry = document.querySelector('.gallery-masonry');

  if (galleryMasonry) {
    let galleryData = [];

    try {
      const response = await fetch('/api/gallery');
      if (!response.ok) throw new Error('Could not load gallery.');
      galleryData = await response.json();
    } catch {
      galleryMasonry.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: var(--text-secondary);">Start the backend with npm start to load gallery items.</div>';
      return;
    }

    galleryMasonry.innerHTML = galleryData.map(item => `
      <div class="gallery-item" data-category="${escapeHtml(item.category).toLowerCase()}" tabindex="0" role="button" aria-label="View image: ${escapeHtml(item.title)}">
        <img src="${escapeHtml(item.url)}" alt="${escapeHtml(item.title)}" loading="lazy" onerror="this.src='images/placeholder.webp'">
        <div class="gallery-overlay">
          <span class="gallery-category">${escapeHtml(item.category)}</span>
          <span class="gallery-zoom-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/></svg>
          </span>
        </div>
        <div class="gallery-post-content">
          <h3>${escapeHtml(item.title)}</h3>
          <p>${escapeHtml(item.description)}</p>
        </div>
      </div>
    `).join('');
  }

  // ════════════════════════════════════════════════════
  // CATEGORY FILTER
  // ════════════════════════════════════════════════════
  const filterBtns = document.querySelectorAll('.filter-btn');
  let galleryItems = document.querySelectorAll('.gallery-item');

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter;

      // Update active button
      filterBtns.forEach(b => {
        b.classList.remove('active');
        b.setAttribute('aria-selected', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');
      
      if (filter === 'all') {
        galleryMasonry.classList.remove('post-view');
      } else {
        galleryMasonry.classList.add('post-view');
      }

      // Filter items with animation
      galleryItems.forEach(item => {
        const category = item.dataset.category;
        const shouldShow = filter === 'all' || category === filter;

        if (shouldShow) {
          item.classList.remove('hidden');
          item.classList.remove('fade-out');
          void item.offsetWidth; // Trigger reflow
          item.classList.add('fade-in');
        } else {
          item.classList.add('fade-out');
          setTimeout(() => {
            item.classList.add('hidden');
            item.classList.remove('fade-out');
            item.classList.remove('fade-in');
          }, 350);
        }
      });
    });
  });

  // ════════════════════════════════════════════════════
  // LIGHTBOX
  // ════════════════════════════════════════════════════
  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightbox-img');
  const lightboxCounter = document.getElementById('lightbox-counter');
  const lightboxClose = lightbox?.querySelector('.lightbox-close');
  const lightboxPrev = lightbox?.querySelector('.lightbox-prev');
  const lightboxNext = lightbox?.querySelector('.lightbox-next');
  const lightboxBackdrop = lightbox?.querySelector('.lightbox-backdrop');
  const lightboxTitle = document.getElementById('lightbox-title');
  const lightboxDesc = document.getElementById('lightbox-desc');

  if (!lightbox) return; // Exit if not on a page with a lightbox

  let currentIndex = 0;
  let visibleItems = [];

  function getVisibleItems() {
    return Array.from(galleryItems).filter(item => !item.classList.contains('hidden'));
  }

  function openLightbox(index) {
    visibleItems = getVisibleItems();
    if (index < 0 || index >= visibleItems.length) return;

    currentIndex = index;
    const item = visibleItems[currentIndex];
    const img = item.querySelector('img');

    lightboxImg.src = img.src;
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
    lightbox.classList.add('active');
    lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    lightboxClose.focus();
  }

  function closeLightbox() {
    lightbox.classList.remove('active');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (visibleItems[currentIndex]) {
      visibleItems[currentIndex].focus();
    }
  }

  function showPrev() {
    visibleItems = getVisibleItems();
    if (visibleItems.length === 0) return;
    currentIndex = (currentIndex - 1 + visibleItems.length) % visibleItems.length;
    updateLightboxImage();
  }

  function showNext() {
    visibleItems = getVisibleItems();
    if (visibleItems.length === 0) return;
    currentIndex = (currentIndex + 1) % visibleItems.length;
    updateLightboxImage();
  }

  function updateLightboxImage() {
    const item = visibleItems[currentIndex];
    if (!item) return;

    const img = item.querySelector('img');
    lightboxImg.style.opacity = '0';
    lightboxImg.style.transform = 'scale(0.95)';

    setTimeout(() => {
      lightboxImg.src = img.src;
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
      lightboxImg.style.opacity = '1';
      lightboxImg.style.transform = 'scale(1)';
    }, 200);
  }

  lightboxImg.style.transition = 'opacity 200ms ease, transform 200ms ease';

  // Click handlers — gallery items
  galleryItems.forEach(item => {
    item.addEventListener('click', (e) => {
      if (!galleryMasonry.classList.contains('post-view')) {
        const category = item.dataset.category;
        const filterBtn = document.querySelector(`.filter-btn[data-filter="${category}"]`);
        if (filterBtn) {
          filterBtn.click();
        } else {
           galleryMasonry.classList.add('post-view');
        }
        setTimeout(() => {
          const y = item.getBoundingClientRect().top + window.scrollY - 100;
          window.scrollTo({ top: y, behavior: 'smooth' });
        }, 400);
      } else {
        visibleItems = getVisibleItems();
        const index = visibleItems.indexOf(item);
        if (index !== -1) openLightbox(index);
      }
    });

    item.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        visibleItems = getVisibleItems();
        const index = visibleItems.indexOf(item);
        if (index !== -1) openLightbox(index);
      }
    });
  });

  lightboxClose.addEventListener('click', closeLightbox);
  lightboxBackdrop.addEventListener('click', closeLightbox);
  lightboxPrev.addEventListener('click', (e) => { e.stopPropagation(); showPrev(); });
  lightboxNext.addEventListener('click', (e) => { e.stopPropagation(); showNext(); });

  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('active')) return;
    switch (e.key) {
      case 'Escape': closeLightbox(); break;
      case 'ArrowLeft': e.preventDefault(); showPrev(); break;
      case 'ArrowRight': e.preventDefault(); showNext(); break;
      case 'Tab':
        e.preventDefault();
        if (e.shiftKey) lightboxPrev.focus();
        else lightboxNext.focus();
        break;
    }
  });

  lightboxImg.addEventListener('click', (e) => {
    e.stopPropagation();
    lightboxImg.classList.toggle('zoomed');
  });

  let touchStartX = 0;
  let touchEndX = 0;

  lightbox.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].screenX;
  }, { passive: true });

  lightbox.addEventListener('touchend', (e) => {
    touchEndX = e.changedTouches[0].screenX;
    const swipeDistance = touchEndX - touchStartX;
    if (Math.abs(swipeDistance) > 50) {
      if (swipeDistance > 0) showPrev();
      else showNext();
    }
  }, { passive: true });
});

function escapeHtml(value) {
  return String(value || '').replace(/[&<>"']/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;'
  }[char]));
}
