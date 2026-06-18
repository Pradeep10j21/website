with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

checks = [
    ('Logo replaced with No Name AI', 'No Name AI</span>' in content),
    ('logo-mb SVG removed', 'class="logo logo-mb"' not in content),
    ('logo-dk SVG removed', 'class="logo logo-dk"' not in content),
    ('hero transition text updated', '<p data-astro-cid-3rse3tms>No Name AI</p>' in content),
    ('Cursor hidden', 'data-component="Cursor" style="display: none !important;"' in content),
    ('Loading screen present', 'id="custom-loader"' in content),
]
for name, result in checks:
    print(('[OK] ' if result else '[FAIL] ') + name)
