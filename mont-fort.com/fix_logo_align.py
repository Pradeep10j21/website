with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_logo_start = content.find('<div data-astro-cid-226k2nfd style="display:flex;align-items:center;gap:0;white-space:nowrap;">')

# Find matching close div
depth = 0
i = old_logo_start
while i < len(content):
    if content[i:i+4] == '<div':
        depth += 1
    elif content[i:i+6] == '</div>':
        depth -= 1
        if depth == 0:
            old_logo_end = i + 6
            break
    i += 1

# New logo: use the actual site favicon as the brand icon, shifted right to align with original
# Original logo was around 15% from left - add margin-left to push it right
new_logo = '''<div data-astro-cid-226k2nfd style="display:flex;align-items:center;gap:0;white-space:nowrap;margin-left:80px;">
              <img src="/_astro/favicon_R1w72.webp" alt="No Name AI" data-astro-cid-226k2nfd style="width:38px;height:38px;object-fit:contain;flex-shrink:0;" />
              <div data-astro-cid-226k2nfd style="width:1px;height:44px;background:#2D628C;margin:0 20px;flex-shrink:0;opacity:0.7;"></div>
              <span data-astro-cid-226k2nfd style="font-size:clamp(1.4rem,2.5vw,2.2rem);font-weight:300;letter-spacing:0.28em;color:#2D628C;text-transform:uppercase;white-space:nowrap;font-family:inherit;">NO NAME AI</span>
            </div>'''

content = content[:old_logo_start] + new_logo + content[old_logo_end:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated logo alignment - moved right, using site favicon as brand icon')
