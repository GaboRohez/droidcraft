#!/bin/bash

# DroidCraft - Quick Setup
# This script installs dependencies and makes droidcraft globally accessible

echo "=================================================="
echo "  DroidCraft - Android Code Generator"
echo "  Crafting Android Features Like a Pro ⚒️"
echo "=================================================="
echo ""

# Check Python version
python3 --version > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

echo "✓ Python 3 detected"

# Check pip
pip3 --version > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✓ pip3 detected"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Failed to install dependencies."
    echo "Try manually: pip3 install questionary"
    exit 1
fi

echo "✓ Dependencies installed"

# Get absolute path to droidcraft.py
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
DROIDCRAFT_PATH="$SCRIPT_DIR/droidcraft.py"

# Install globally
echo ""
echo "Installing droidcraft command globally..."

# Option 1: Try /usr/local/bin (requires sudo on some systems)
if [ -w "/usr/local/bin" ]; then
    ln -sf "$DROIDCRAFT_PATH" /usr/local/bin/droidcraft
    chmod +x "$DROIDCRAFT_PATH"
    echo "✓ Installed to /usr/local/bin/droidcraft"
    INSTALL_SUCCESS=true
else
    # Try with sudo
    echo "  (requires sudo permission)"
    sudo ln -sf "$DROIDCRAFT_PATH" /usr/local/bin/droidcraft
    if [ $? -eq 0 ]; then
        sudo chmod +x "$DROIDCRAFT_PATH"
        echo "✓ Installed to /usr/local/bin/droidcraft"
        INSTALL_SUCCESS=true
    else
        INSTALL_SUCCESS=false
    fi
fi

# Fallback: Add alias to shell config
if [ "$INSTALL_SUCCESS" != true ]; then
    echo "⚠️  Could not install to /usr/local/bin"
    echo "   Adding alias to your shell config instead..."
    
    # Detect shell
    if [ -n "$ZSH_VERSION" ]; then
        SHELL_CONFIG="$HOME/.zshrc"
    elif [ -n "$BASH_VERSION" ]; then
        SHELL_CONFIG="$HOME/.bash_profile"
    else
        SHELL_CONFIG="$HOME/.profile"
    fi
    
    # Add alias if not exists
    if ! grep -q "alias droidcraft=" "$SHELL_CONFIG" 2>/dev/null; then
        echo "" >> "$SHELL_CONFIG"
        echo "# DroidCraft - Android Code Generator" >> "$SHELL_CONFIG"
        echo "alias droidcraft='python3 \"$DROIDCRAFT_PATH\"'" >> "$SHELL_CONFIG"
        echo "✓ Alias added to $SHELL_CONFIG"
        echo "  Run: source $SHELL_CONFIG"
    else
        echo "✓ Alias already exists in $SHELL_CONFIG"
    fi
fi

echo ""
echo "=================================================="
echo "  ✅ Installation completed successfully!"
echo "=================================================="
echo ""
echo "Usage:"
echo "  droidcraft         # Run from any Android project"
echo ""
echo "Navigate to your Android project and run 'droidcraft'!"
echo ""
