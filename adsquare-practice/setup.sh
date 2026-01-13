#!/bin/bash
# Adsquare Quiz Practice - Automated Setup

echo "=========================================="
echo "Adsquare Quiz Practice Environment Setup"
echo "=========================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate  # For Mac/Linux
# On Windows: venv\Scripts\activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To activate the environment:"
echo "  source venv/bin/activate  # Mac/Linux"
echo "  venv\\Scripts\\activate    # Windows"
echo ""
echo "To start practicing:"
echo "  python playground.py"
echo "  python questions/pandas/q01_boolean_filtering.py"
echo ""
