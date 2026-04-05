import os
import re
import zipfile

script_dir = os.path.dirname(os.path.abspath(__file__))
design_root = os.path.join(script_dir, '..', 'design')

export_dir = os.path.join(design_root, 'penpot_flat_export')
if not os.path.isdir(export_dir):
    for entry in os.listdir(design_root):
        if entry.endswith('_flat_export'):
            export_dir = os.path.join(design_root, entry)
            break

html_dir = os.path.join(export_dir, 'html')

if not os.path.exists(html_dir):
    print(f"Error: Could not find {html_dir}")
    exit()

all_files = os.listdir(html_dir)


def get_base_name(filename):
    base = filename.replace('.html', '')
    base = re.sub(r'_dark(?:_mode)?.*$', '', base)
    base = re.sub(
        r'_(alara_aris|benjamin_walsh|cathy_chen|unknown).*$', '', base)
    base = re.sub(r'_light(?:_mode)?.*$', '', base)
    base = re.sub(r'_\d+$', '', base)
    return base


unique_screens = {}

for f in all_files:
    if f.endswith('.html'):
        base_name = get_base_name(f)
        if base_name not in unique_screens:
            unique_screens[base_name] = []
        unique_screens[base_name].append(f)

# Extract just the suggested core files
core_files = [files[0] for base, files in sorted(unique_screens.items())]

print(f"Reduced {len(all_files)} files to {len(core_files)} core templates.")

# Chunk into batches of 30 (to bypass the 32-file limit)
batch_size = 30
batches = [core_files[i:i + batch_size]
           for i in range(0, len(core_files), batch_size)]

# Create the ZIP files
for index, batch in enumerate(batches):
    zip_filename = os.path.join(export_dir, f'import_batch_{index + 1}.zip')

    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file in batch:
            file_path = os.path.join(html_dir, file)
            # arcname prevents the zip from containing the full computer folder path structure
            zipf.write(file_path, arcname=file)

    print(
        f"✅ Created {os.path.basename(zip_filename)} containing {len(batch)} files.")
