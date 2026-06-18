import os
import re

astro_dir = r"C:\Users\hp\Desktop\website\mont-fort.com\_astro"

pattern_eq = re.compile(r'\?\s+\?\s*=')
pattern_nullish = re.compile(r'\?\s+\?')

fixed_files = 0

for root, dirs, files in os.walk(astro_dir):
    for file in files:
        if file.endswith('.js'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = pattern_eq.sub('??=', content)
            new_content = pattern_nullish.sub('??', new_content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                fixed_files += 1

print(f"Fixed nullish coalescing syntax in {fixed_files} files.")
