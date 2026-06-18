with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the current logo div we injected and replace it
old_logo_start = content.find('<div data-astro-cid-226k2nfd style="display:flex;align-items:center;gap:0;white-space:nowrap;">')
if old_logo_start == -1:
    print('Looking for other logo div...')
    old_logo_start = content.find('class="logo-icon"')
    if old_logo_start != -1:
        old_logo_start = content.rfind('<div', 0, old_logo_start)

if old_logo_start != -1:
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
    print(f'Found logo div: {old_logo_start} to {old_logo_end}')
    print('Old content:', content[old_logo_start:old_logo_start+100])
else:
    print('Logo div not found!')
