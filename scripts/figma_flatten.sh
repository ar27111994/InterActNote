#!/bin/bash
# This script flattens the Figma export structure for easier import into Figma.

# Navigate to the design root of the project
cd "$(dirname "$0")/../design" || exit

# Create target directories for the flat files
mkdir -p figma_flat_export/html figma_flat_export/png

# Loop through all directories inside stitch_splash_screen
for dir in stitch_splash_screen/*/; do
    # Remove trailing slash to get the exact folder name
    dir=${dir%/}
    folder_name=$(basename "$dir")
    
    # Copy and rename HTML files (Added the missing space after 'if')
    if [ -f "$dir/code.html" ]; then
        cp "$dir/code.html" "figma_flat_export/html/${folder_name}.html"
    fi
    
    # Copy and rename PNG files (useful for quick reference mapping)
    if [ -f "$dir/screen.png" ]; then
        cp "$dir/screen.png" "figma_flat_export/png/${folder_name}.png"
    fi
done

echo "Successfully flattened $(ls figma_flat_export/html | wc -l) HTML files ready for Figma!"