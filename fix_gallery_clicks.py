import re

# 1. Update gallery.css
with open('css/gallery.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Change black background to card background
css = css.replace('background: #000;', 'background: var(--card-bg);')

# Make entire item clickable in post view
css = css.replace('cursor: zoom-in;', '/* cursor: zoom-in; */')
css_post_item = '''.gallery-masonry.post-view .gallery-item {
  width: 100%;
  max-width: 600px;
  background: var(--card-bg);
  box-shadow: var(--shadow-md);
  border-radius: var(--radius-xl);
  margin-bottom: 0;
  display: flex;
  flex-direction: column;
}'''

css_post_item_new = '''.gallery-masonry.post-view .gallery-item {
  width: 100%;
  max-width: 600px;
  background: var(--card-bg);
  box-shadow: var(--shadow-md);
  border-radius: var(--radius-xl);
  margin-bottom: 0;
  display: flex;
  flex-direction: column;
  cursor: zoom-in;
}'''
css = css.replace(css_post_item, css_post_item_new)

with open('css/gallery.css', 'w', encoding='utf-8') as f:
    f.write(css)


# 2. Update gallery.js
with open('js/gallery.js', 'r', encoding='utf-8') as f:
    js = f.read()

js_old = '''      } else {
        // If we are ALREADY in Post View, clicking the image opens the lightbox zoom
        // Check if the click was actually on the image
        if (e.target.tagName.toLowerCase() === 'img') {
          visibleItems = getVisibleItems();
          const index = visibleItems.indexOf(item);
          if (index !== -1) {
            openLightbox(index);
          }
        }
      }'''

js_new = '''      } else {
        // If we are ALREADY in Post View, clicking ANYWHERE on the post opens the lightbox zoom
        visibleItems = getVisibleItems();
        const index = visibleItems.indexOf(item);
        if (index !== -1) {
          openLightbox(index);
        }
      }'''

js = js.replace(js_old, js_new)

with open('js/gallery.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Fixed black spot and clickability")
