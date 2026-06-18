import os
import re

astro_dir = r"C:\Users\hp\Desktop\website\mont-fort.com\_astro"

# Regex to match `? .` followed by a letter, underscore, dollar sign, parenthesis, or bracket
# This avoids matching ternary operators like `? .5`
pattern = re.compile(r'\?\s+\.([a-zA-Z_$\(\[])')

fixed_files = 0

for root, dirs, files in os.walk(astro_dir):
    for file in files:
        if file.endswith('.js'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = pattern.sub(r'?.\1', content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                fixed_files += 1

print(f"Fixed optional chaining syntax in {fixed_files} files.")
