import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We need to replace everything from <div class="testimonial-dots" to <section class="cta-section"
pattern = r'(<div class="testimonial-dots" role="tablist" aria-label="Testimonial navigation">.*?</div>)\s*<!-- â•.*?6\. CTA SECTION.*?-->'

replacement = r'''\1
          <button class="testimonial-arrow testimonial-arrow--next" aria-label="Next testimonial"><i class="ph-bold ph-arrow-right"></i></button>
        </div>
      </div>
    </div>
  </section>

  <!-- ════════════════════════════════════════════════════════════════════════
       6. CTA SECTION
       ════════════════════════════════════════════════════════════════════════ -->'''

if re.search(pattern, content, flags=re.DOTALL):
    content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Success")
else:
    print("Failed to match")
