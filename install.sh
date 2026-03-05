#!/bin/bash

# DroidCraft - Quick Setup
# This script installs dependencies and runs the generator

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

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================================="
    echo "  ✅ Setup completed successfully!"
    echo "=================================================="
    echo ""
    echo "To run DroidCraft, use:"
    echo "  python3 droidcraft.py"
    echo ""
else
    echo ""
    echo "❌ Failed to install dependencies."
    echo "Try manually: pip3 install questionary"
    exit 1
fi
