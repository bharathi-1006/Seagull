import re

with open('css/gallery.css', 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Inject Post View Styles before Lightbox section
post_view_styles = '''
/* ── Post View Styles (Category Filter) ── */
.gallery-masonry.post-view {
  columns: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-3xl);
}

.gallery-masonry.post-view .gallery-item {
  width: 100%;
  max-width: 800px;
  background: var(--card-bg);
  box-shadow: var(--shadow-md);
  border-radius: var(--radius-xl);
  margin-bottom: 0;
  display: flex;
  flex-direction: column;
}

.gallery-masonry.post-view .gallery-item img {
  border-radius: var(--radius-xl) var(--radius-xl) 0 0;
  transform: none !important; /* Disable hover scale in post view */
}

.gallery-masonry.post-view .gallery-item:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-xl);
}

.gallery-masonry.post-view .gallery-overlay {
  display: none; /* Hide overlay in post view */
}

.gallery-post-content {
  display: none; /* Hidden in Grid View */
  padding: var(--space-xl);
}

.gallery-masonry.post-view .gallery-post-content {
  display: block; /* Visible in Post View */
}

.gallery-post-content h3 {
  color: var(--color-primary);
  margin-bottom: var(--space-sm);
}

.gallery-post-content p {
  color: var(--text-secondary);
  font-size: var(--fs-body);
  line-height: var(--lh-relaxed);
  margin: 0;
}

'''

css = css.replace('/* ── Lightbox ── */', post_view_styles + '/* ── Lightbox ── */')

# 2. Rewrite Lightbox Styles
# Find everything from "/* ── Lightbox ── */" to "/* ====" (which is the start of responsive section)
lightbox_pattern = re.compile(r'/\* ── Lightbox ── \*/.*?/\* ================================================================', re.DOTALL)

new_lightbox_css = '''/* ── Lightbox ── */
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 2000;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  visibility: hidden;
  transition: opacity var(--dur-base) var(--ease-out),
              visibility var(--dur-base) var(--ease-out);
}

.lightbox.active {
  opacity: 1;
  visibility: visible;
}

.lightbox-backdrop {
  position: absolute;
  inset: 0;
  background: rgba(26, 26, 46, 0.92);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
}

.lightbox-scroll-wrapper {
  position: relative;
  z-index: 1;
  width: 100%;
  height: 100%;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: var(--space-4xl) var(--space-md);
}

.lightbox-content {
  background: var(--card-bg);
  border-radius: var(--radius-xl);
  overflow: hidden;
  max-width: 900px;
  width: 100%;
  box-shadow: var(--shadow-2xl);
  display: flex;
  flex-direction: column;
  margin: auto;
  transform: translateY(20px);
  transition: transform var(--dur-base) var(--ease-out);
}

.lightbox.active .lightbox-content {
  transform: translateY(0);
}

.lightbox-image-container {
  position: relative;
  width: 100%;
  background: #000;
  display: flex;
  justify-content: center;
  align-items: center;
  overflow: hidden;
}

.lightbox-image {
  width: 100%;
  max-height: 70vh;
  object-fit: contain;
  cursor: zoom-in;
  transition: transform 300ms cubic-bezier(0.2, 0, 0.2, 1);
  transform-origin: center center;
}

.lightbox-image.zoomed {
  transform: scale(2);
  cursor: zoom-out;
}

.zoom-hint {
  position: absolute;
  top: 16px;
  right: 16px;
  background: rgba(0,0,0,0.6);
  color: #fff;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.85rem;
  pointer-events: none;
  opacity: 0;
  transition: opacity 300ms ease;
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  gap: 6px;
}

.lightbox-image-container:hover .zoom-hint {
  opacity: 1;
}

.lightbox-post-content {
  padding: var(--space-2xl);
  background: var(--card-bg);
}

.lightbox-post-content h3 {
  color: var(--color-primary);
  margin-bottom: var(--space-sm);
  font-size: var(--fs-h3);
}

.lightbox-post-content p {
  color: var(--text-secondary);
  font-size: var(--fs-body-lg);
  line-height: var(--lh-relaxed);
  margin: 0;
}

/* Close Button */
.lightbox-close {
  position: fixed;
  top: 24px;
  right: 28px;
  z-index: 10;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: var(--white);
  font-size: 1.8rem;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--dur-fast) var(--ease-out);
  line-height: 1;
}

.lightbox-close:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: rotate(90deg) scale(1.1);
}

/* Nav Arrows */
.lightbox-prev,
.lightbox-next {
  position: fixed;
  top: 50%;
  transform: translateY(-50%);
  z-index: 10;
  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: var(--white);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--dur-fast) var(--ease-out);
}

.lightbox-prev { left: 24px; }
.lightbox-next { right: 24px; }

.lightbox-prev:hover,
.lightbox-next:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-50%) scale(1.1);
}

.lightbox-prev:hover { transform: translateY(-50%) scale(1.1) translateX(-3px); }
.lightbox-next:hover { transform: translateY(-50%) scale(1.1) translateX(3px); }

/* Counter */
.lightbox-counter {
  position: fixed;
  bottom: 28px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 10;
  font-family: var(--font-heading);
  font-size: var(--fs-small);
  font-weight: var(--fw-semibold);
  color: rgba(255, 255, 255, 0.7);
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  padding: 8px 20px;
  border-radius: var(--radius-pill);
  border: 1px solid rgba(255, 255, 255, 0.12);
}

/* ================================================================'''

css = lightbox_pattern.sub(new_lightbox_css, css)

with open('css/gallery.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("gallery.css updated successfully!")
