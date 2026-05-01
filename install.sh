#!/bin/bash
# DBX One-Step Installer

echo "🚀 Starting DBX Installation..."

# 1. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Upgrade pip and install
pip install --upgrade pip
pip install -e .

# 3. Bootstrap configuration
python3 scripts/init_dbx.py

echo "✅ Installation Complete!"
echo ""
echo "To start using DBX, run:"
echo "  source .venv/bin/activate"
echo "  dbx system validate"
echo ""
echo "Next steps: Run 'dbx init' to connect your database."
