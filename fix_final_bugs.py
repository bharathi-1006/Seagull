import re

def fix_index():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We wiped the end of the carousel layout. Restore it.
    broken_html = """          </div>
          
  <!-- â•"""
    
    fixed_html = """          </div>
          <button class="testimonial-arrow testimonial-arrow--next" aria-label="Next testimonial"><i class="ph-bold ph-arrow-right"></i></button>
        </div>

      </div>
    </div>
  </section>

  <!-- â•"""
    
    if broken_html in content:
        content = content.replace(broken_html, fixed_html)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print("Fixed index.html layout")
    else:
        print("index.html broken layout string not found, might have been different or already fixed.")


def fix_centers():
    with open('centers.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the mangled lightbulb
    content = content.replace("<span>ðŸ’¡</span>", "<span><i class=\"ph-fill ph-lightbulb\"></i></span>")
    
    # Replace the mangled hourglass clock
    content = content.replace("â °", "<i class=\"ph-fill ph-hourglass\"></i>")
    
    with open('centers.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed centers.html mangled icons")

fix_index()
fix_centers()
