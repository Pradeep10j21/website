import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The new branding text as a styled element
new_logo_html = '''<div style="display: flex; align-items: center; gap: 20px;">
              <svg class="logo-icon" data-astro-cid-226k2nfd="true" xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 311 311" fill="none" focusable="false" aria-hidden="true">
                <path fill="#2D628C" d="M155.5 0 0 87.5l155.5 87.5L311 87.5zm0 136 0 87.483-155.5-.467L0 87.483zm0 0 155.5 87.483 0-87.483z"/>
              </svg>
              <span style="font-family: inherit; font-size: 2.8rem; font-weight: 300; letter-spacing: 0.25em; color: #2D628C; text-transform: uppercase;">No Name AI</span>
            </div>'''

# Replace logo-mb SVG (the first one, mobile version)
# Find the full svg with class="logo logo-mb"
logo_mb_start = content.find('<svg\n              class="logo logo-mb"')
if logo_mb_start == -1:
    logo_mb_start = content.find('class="logo logo-mb"')
    # go back to find the <svg
    logo_mb_start = content.rfind('<svg', 0, logo_mb_start)

if logo_mb_start != -1:
    # Find matching </svg>
    svg_count = 0
    i = logo_mb_start
    while i < len(content):
        if content[i:i+4] == '<svg':
            svg_count += 1
        elif content[i:i+6] == '</svg>':
            svg_count -= 1
            if svg_count == 0:
                logo_mb_end = i + 6
                break
        i += 1
    
    print(f"logo-mb found at {logo_mb_start} to {logo_mb_end}")
    
    # Now find and replace logo-dk too
    logo_dk_start = content.find('class="logo logo-dk"', logo_mb_end)
    if logo_dk_start != -1:
        logo_dk_start = content.rfind('<svg', 0, logo_dk_start)
        svg_count = 0
        i = logo_dk_start
        while i < len(content):
            if content[i:i+4] == '<svg':
                svg_count += 1
            elif content[i:i+6] == '</svg>':
                svg_count -= 1
                if svg_count == 0:
                    logo_dk_end = i + 6
                    break
            i += 1
        print(f"logo-dk found at {logo_dk_start} to {logo_dk_end}")
        
        # Replace both logo SVGs with one new element
        # First replace logo-mb with the new element
        content = content[:logo_mb_start] + new_logo_html + content[logo_mb_end:]
        
        # Recalculate logo-dk position after replacement
        logo_dk_start2 = content.find('class="logo logo-dk"', logo_mb_start)
        if logo_dk_start2 != -1:
            logo_dk_start2 = content.rfind('<svg', 0, logo_dk_start2)
            svg_count2 = 0
            i = logo_dk_start2
            while i < len(content):
                if content[i:i+4] == '<svg':
                    svg_count2 += 1
                elif content[i:i+6] == '</svg>':
                    svg_count2 -= 1
                    if svg_count2 == 0:
                        logo_dk_end2 = i + 6
                        break
                i += 1
            print(f"logo-dk new position at {logo_dk_start2} to {logo_dk_end2}")
            content = content[:logo_dk_start2] + '' + content[logo_dk_end2:]
        else:
            print("logo-dk not found after replacement")
    else:
        print("logo-dk not found")
        # Just replace logo-mb
        content = content[:logo_mb_start] + new_logo_html + content[logo_mb_end:]
else:
    print("logo-mb not found!")

# Also fix the hero transition p tags - "Montfort" -> "No Name AI" in the title divs
content = content.replace(
    '<p data-astro-cid-3rse3tms>Montfort</p>',
    '<p data-astro-cid-3rse3tms>No Name AI</p>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Done! Updated index.html')
