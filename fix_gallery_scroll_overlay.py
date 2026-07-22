import re

# 1. Update JS to wait 400ms for animations to finish before scrolling
with open('js/gallery.js', 'r', encoding='utf-8') as f:
    js = f.read()

js_scroll_old = '''        // Wait a tiny bit for the layout to change, then scroll to the item
        setTimeout(() => {
          const y = item.getBoundingClientRect().top + window.scrollY - 100;
          window.scrollTo({ top: y, behavior: 'smooth' });
        }, 100);'''

js_scroll_new = '''        // Wait for the fade-out animation (350ms) to finish before calculating the new scroll position
        setTimeout(() => {
          const y = item.getBoundingClientRect().top + window.scrollY - 100;
          window.scrollTo({ top: y, behavior: 'smooth' });
        }, 400);'''

js = js.replace(js_scroll_old, js_scroll_new)

with open('js/gallery.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Updated scroll timeout in gallery.js")

# 2. Update CSS to enforce no overlay on mobile in Post View
with open('css/gallery.css', 'r', encoding='utf-8') as f:
    css = f.read()

css_overlay_old = '''.gallery-masonry.post-view .gallery-overlay {
  display: none; /* Hide overlay in post view */
}'''

css_overlay_new = '''.gallery-masonry.post-view .gallery-overlay {
  display: none !important; /* Hide overlay in post view, overriding mobile media queries */
}'''

css = css.replace(css_overlay_old, css_overlay_new)

with open('css/gallery.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated overlay css in gallery.css")
