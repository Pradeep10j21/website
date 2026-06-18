with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Inject a custom style block just before </head> to fix alignment
custom_css = '''
<style>
  /* Fix No Name AI hero logo alignment */
  .hero-inner [data-astro-cid-226k2nfd]:first-child {
    display: flex !important;
    align-items: center !important;
    white-space: nowrap !important;
    flex-wrap: nowrap !important;
  }
  .hero-inner [data-astro-cid-226k2nfd] span {
    white-space: nowrap !important;
  }
</style>
'''

content = content.replace('</head>', custom_css + '</head>', 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Added CSS fix')
