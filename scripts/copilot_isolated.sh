#!/bin/bash
#
# Launches GitHub Copilot CLI in a clean, isolated environment.
# v2: Takes the path to a specific plugin as an argument to ensure it's loaded.
#

# --- CONFIGURATION ---
# The plugin you want to isolate. In your case, it's "figma".
PLUGIN_NAME="figma"
# ---

# 1. Check if the user provided the path to the plugin directory.
if [ -z "$1" ]; then
  echo "❌ ERROR: Please provide the full path to your '$PLUGIN_NAME' plugin directory as the first argument."
  echo
  echo "➡️  First, find the exact path by running this command in your terminal:"
  echo "   find ~/.copilot -type d -name \"$PLUGIN_NAME\""
  echo
  echo "➡️  Then, run this script again with the path:"
  echo "   ./copilot-isolated.sh /path/to/your/figma/plugin"
  exit 1
fi

PLUGIN_SOURCE_PATH="$1"

# 2. Verify the provided path is a real directory.
if [ ! -d "$PLUGIN_SOURCE_PATH" ]; then
    echo "❌ ERROR: The path you provided does not exist: $PLUGIN_SOURCE_PATH"
    exit 1
fi

# 3. Create the isolated environment.
export ISOLATED_HOME="/tmp/copilot_isolate_$$"
PLUGIN_INSTALL_DIR="$ISOLATED_HOME/.copilot/installed-plugins"
mkdir -p "$ISOLATED_HOME/.config"
mkdir -p "$PLUGIN_INSTALL_DIR"

echo "✅ Created isolated environment at $ISOLATED_HOME"

# 4. Symlink essential configs to stay logged in.
ln -s ~/.config/github-copilot-cli "$ISOLATED_HOME/.config/github-copilot-cli"
ln -s ~/.copilot/config.json "$ISOLATED_HOME/.copilot/config.json"
ln -s ~/.copilot/mcp-config.json "$ISOLATED_HOME/.copilot/mcp-config.json"

# 5. Symlink ONLY the specific plugin you need.
ln -s "$PLUGIN_SOURCE_PATH" "$PLUGIN_INSTALL_DIR/$PLUGIN_NAME"

echo "✅ Linked '$PLUGIN_NAME' plugin into the isolated environment."
echo "--------------------------------------------------------"

# 6. Launch the CLI scoped to this clean environment.
cd .. # Ensure we're in the project root.
HOME="$ISOLATED_HOME" copilot --yolo

# 7. Clean up after the session ends.
echo "--------------------------------------------------------"
echo "✅ Cleaning up isolated environment..."
rm -rf "$ISOLATED_HOME"
echo "Done."