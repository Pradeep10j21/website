import re
import shutil

# Restore from original
src = 'C:/Users/hp/Desktop/website/index.html'
dest = 'C:/Users/hp/Desktop/website/mont-fort.com/index.html'

with open(src, 'r', encoding='utf-8') as f:
    content = f.read()

print(f'Loaded original: {len(content)} bytes')

# 1. Hide cursor - only the top-level cursor div
content = content.replace('data-component="Cursor"', 'data-component="Cursor" style="display: none !important;"', 1)

# 2. Replace 'Montfort' text in nav spans and headings only (NOT in class names, hrefs, data attributes)
# Strategy: Replace text nodes inside specific HTML tags
def replace_montfort_in_tag(match):
    tag_open = match.group(1)
    inner = match.group(2)
    tag_close = match.group(3)
    # Only replace if inner text is pure text (no child tags)
    if '<' not in inner and 'Montfort' in inner:
        inner = inner.replace('Montfort', 'No Name AI')
    return tag_open + inner + tag_close

# Replace in span tags
content = re.sub(r'(<span[^>]*>)(.*?)(</span>)', replace_montfort_in_tag, content, flags=re.DOTALL)
# Replace in h1/h2/h3/h4 tags (text only)
content = re.sub(r'(<h[1-6][^>]*>)(.*?)(</h[1-6]>)', replace_montfort_in_tag, content, flags=re.DOTALL)
# Replace in title tag
content = re.sub(r'(<title>)(.*?)(</title>)', replace_montfort_in_tag, content, flags=re.DOTALL)

# 3. Replace paragraph text with xxxxxx - only <p> tags that contain plain text, not SVGs
def replace_p_text(match):
    tag_open = match.group(1)
    attrs = match.group(2)
    inner = match.group(3)
    # Skip if inner content has child HTML tags (SVG, divs, etc.)
    if '<' in inner:
        return match.group(0)
    # Skip if it's empty or whitespace
    if not inner.strip():
        return match.group(0)
    return tag_open + attrs + '>xxxxxx</p>'

content = re.sub(r'(<p)([^>]*)>(.*?)</p>', replace_p_text, content, flags=re.DOTALL)

# 4. Inject split loading screen right after <body>
# First extract the favicon path from the HTML
favicon_match = re.search(r'<link rel="icon" href="([^"]+)"', content)
favicon_path = favicon_match.group(1) if favicon_match else '/_astro/favicon_R1w72.webp'
print(f'Favicon: {favicon_path}')

loading_screen_html = '''<div id="custom-loader" style="position: fixed; inset: 0; z-index: 999999; display: flex; flex-direction: column; pointer-events: none;">
    <div id="loader-top" style="flex: 1; background: #2e2e2e; transition: transform 1.2s cubic-bezier(0.77, 0, 0.175, 1); display: flex; align-items: flex-end; justify-content: center; overflow: hidden; padding-bottom: 2px;">
        <div style="transform: translateY(50%); display: flex; align-items: center; justify-content: center;">
            <img src="''' + favicon_path + '''" alt="Logo" style="height: 60px; width: 60px; object-fit: contain;" />
        </div>
    </div>
    <div id="loader-bottom" style="flex: 1; background: #2e2e2e; transition: transform 1.2s cubic-bezier(0.77, 0, 0.175, 1); display: flex; align-items: flex-start; justify-content: center; overflow: hidden; padding-top: 2px;">
        <div style="transform: translateY(-50%); display: flex; align-items: center; justify-content: center;">
            <img src="''' + favicon_path + '''" alt="Logo" style="height: 60px; width: 60px; object-fit: contain; visibility: hidden;" />
        </div>
    </div>
</div>
<script>
  (function() {
    var loaderTop = null;
    var loaderBottom = null;
    function triggerSplit() {
      loaderTop = document.getElementById("loader-top");
      loaderBottom = document.getElementById("loader-bottom");
      if (loaderTop && loaderBottom) {
        loaderTop.style.transform = "translateY(-100%)";
        loaderBottom.style.transform = "translateY(100%)";
        setTimeout(function() {
          var loader = document.getElementById("custom-loader");
          if (loader) loader.remove();
        }, 1300);
      }
    }
    window.addEventListener("load", function() {
      setTimeout(triggerSplit, 800);
    });
  })();
</script>
'''

content = content.replace('<body>', '<body>\n' + loading_screen_html, 1)

with open(dest, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Written to {dest}: {len(content)} bytes')
print('Done!')
