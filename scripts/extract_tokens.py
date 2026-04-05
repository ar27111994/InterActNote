import json
import os
import re

# 1. Safely resolve the project root regardless of where the script is run from
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, '..'))

design_root = os.path.join(project_root, 'design')
theme_names = ('nexus_blue', 'azure_ledger')

design_dirs = []
for root, dirnames, _ in os.walk(design_root):
    for dirname in dirnames:
        if dirname in theme_names:
            design_dirs.append(os.path.join(root, dirname))

design_dirs.sort()
colors = {}

# 2. Smart Regex: Looks for "**Token Name:** #HEX" or "**Name:** `token` (#HEX)"
token_pattern = re.compile(
    r'\*\*(.*?)\*\*.*?#([0-9a-fA-F]{3,6})\b', re.IGNORECASE)
fallback_pattern = re.compile(r'#([0-9a-fA-F]{3,6})\b')

for d in design_dirs:
    md_file = os.path.join(d, 'DESIGN.md')
    if os.path.exists(md_file):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
            theme_name = os.path.basename(d)

            # Pass A: Extract named tokens
            matches = token_pattern.findall(content)
            found_hexes = set()

            for name, hx in matches:
                # Clean up the name (e.g., "Primary Container:" -> "primary_container")
                clean_name = name.replace(
                    ':', '').strip().replace(' ', '_').lower()
                hx = hx if len(hx) == 6 else ''.join([c*2 for c in hx])

                colors[f"{theme_name}/{clean_name}"] = f"#{hx.upper()}"
                found_hexes.add(hx.upper())

            # Pass B: Catch any stray hex codes that didn't have a bold title
            all_hexes = fallback_pattern.findall(content)
            unnamed_count = 1
            for hx in all_hexes:
                hx = hx if len(hx) == 6 else ''.join([c*2 for c in hx])
                if hx.upper() not in found_hexes:
                    colors[f"{theme_name}/unnamed_color_{unnamed_count}"] = f"#{hx.upper()}"
                    found_hexes.add(hx.upper())
                    unnamed_count += 1
    else:
        print(f"Warning: Could not find {md_file}")

# 3. Save to JSON
output_path = os.path.join(project_root, 'design', 'tokens.json')
with open(output_path, 'w') as f:
    json.dump(colors, f, indent=2)

print(f"Extracted {len(colors)} Tokens successfully!")
print(json.dumps(colors, indent=2))
