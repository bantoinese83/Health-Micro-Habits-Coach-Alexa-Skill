#!/bin/bash

# Deployment script for Alexa Health Micro-Habits Coach Skill
# This script packages and deploys the Lambda function

set -e

echo "🚀 Starting deployment..."

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo -e "${YELLOW}⚠️  Virtual environment not activated. Activating now...${NC}"
    source venv/bin/activate
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt -q

# Create lambda directory if it doesn't exist
mkdir -p lambda

# Copy lambda function
echo "📋 Copying lambda function..."
cp lambda_function.py lambda/lambda_function.py

# Install dependencies to lambda directory
echo "📦 Installing dependencies to lambda directory..."
pip install -r requirements.txt -t lambda/ --upgrade

# Create deployment package
echo "📦 Creating deployment package..."
cd lambda
zip -r ../lambda-deployment.zip . -q
cd ..

echo -e "${GREEN}✅ Deployment package created: lambda-deployment.zip${NC}"
echo ""
echo "Next steps:"
echo "1. Upload lambda-deployment.zip to AWS Lambda"
echo "2. Set handler to: lambda_function.lambda_handler"
echo "3. Deploy skill with: ask deploy"
echo ""
echo "Or use AWS CLI:"
echo "aws lambda update-function-code --function-name <function-name> --zip-file fileb://lambda-deployment.zip"

