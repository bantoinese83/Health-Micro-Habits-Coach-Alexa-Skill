#!/bin/bash

# Setup script for Alexa Health Micro-Habits Coach Skill
# This script sets up the development environment

set -e

echo "🔧 Setting up Alexa Health Micro-Habits Coach Skill..."

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check Python version
echo "🐍 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found Python $python_version"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}📦 Creating virtual environment...${NC}"
    python3 -m venv venv
else
    echo -e "${GREEN}✅ Virtual environment already exists${NC}"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip -q

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo -e "${BLUE}Next steps:${NC}"
echo "1. Configure ASK CLI: ask configure"
echo "2. Create S3 bucket: aws s3 mb s3://alexa-habit-coach-data"
echo "3. Create Lambda function in AWS Console"
echo "4. Update ask-resources.json with your skill ID"
echo "5. Deploy: ./deploy.sh"
echo ""
echo "For more information, see README.md"

