#!/bin/bash
# Setup script for Selenium Local Search

echo "🚀 Setting up Selenium Local Search..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

# Check if pip is available
if ! command -v pip &> /dev/null; then
    echo "❌ pip is not installed. Installing pip..."
    python3 -m ensurepip --upgrade
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Verify installation
echo "🔍 Verifying installation..."
python3 -c "import selenium; import webdriver_manager; print('✅ Dependencies installed successfully!')"

echo "📋 To get started, try:"
echo "   python src/selenium_search.py --help"
echo ""
echo "🧪 To run a quick test:"
echo "   python src/selenium_search.py --url https://example.com --mode info --json"
echo ""
echo "✨ Setup complete! You're ready to use Selenium Local Search."