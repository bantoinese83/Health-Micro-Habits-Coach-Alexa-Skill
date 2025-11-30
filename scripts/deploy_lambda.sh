#!/bin/bash
# Deploy Lambda function for Alexa Habit Coach

set -e

FUNCTION_NAME="alexa-habit-coach"
ROLE_ARN="arn:aws:iam::207567764406:role/alexa-habit-coach-lambda-role"
REGION="us-east-2"
HANDLER="lambda_function.lambda_handler"
RUNTIME="python3.11"
TIMEOUT=10
MEMORY=512

echo "🚀 Deploying Lambda Function: $FUNCTION_NAME"
echo "=============================================="
echo ""

# Step 1: Create deployment package
echo "Step 1: Creating deployment package..."
cd "$(dirname "$0")"

# Clean previous builds
rm -rf package lambda-deployment.zip

# Create package directory
mkdir -p package

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt -t package/ --quiet

# Copy Lambda code
echo "Copying Lambda code..."
cp lambda/lambda_function.py package/
cp lambda/ai_service.py package/ 2>/dev/null || true

# Create zip file
echo "Creating deployment package..."
cd package
zip -r ../lambda-deployment.zip . -q
cd ..

echo "✅ Package created: lambda-deployment.zip"
echo ""

# Step 2: Check if function exists
echo "Step 2: Checking if function exists..."
if aws lambda get-function --function-name "$FUNCTION_NAME" --region "$REGION" &>/dev/null; then
    echo "Function exists, updating code..."
    
    # Update function code
    aws lambda update-function-code \
        --function-name "$FUNCTION_NAME" \
        --zip-file fileb://lambda-deployment.zip \
        --region "$REGION" \
        > /dev/null
    
    echo "✅ Function code updated"
    
    # Update configuration
    aws lambda update-function-configuration \
        --function-name "$FUNCTION_NAME" \
        --timeout "$TIMEOUT" \
        --memory-size "$MEMORY" \
        --region "$REGION" \
        > /dev/null
    
    echo "✅ Function configuration updated"
else
    echo "Function doesn't exist, creating..."
    
    # Create function
    aws lambda create-function \
        --function-name "$FUNCTION_NAME" \
        --runtime "$RUNTIME" \
        --role "$ROLE_ARN" \
        --handler "$HANDLER" \
        --zip-file fileb://lambda-deployment.zip \
        --timeout "$TIMEOUT" \
        --memory-size "$MEMORY" \
        --region "$REGION" \
        --description "Alexa Habit Coach Skill - Health micro-habits tracking" \
        > /dev/null
    
    echo "✅ Function created"
fi

# Get function ARN
FUNCTION_ARN=$(aws lambda get-function --function-name "$FUNCTION_NAME" --region "$REGION" --query 'Configuration.FunctionArn' --output text)

echo ""
echo "=============================================="
echo "✅ Deployment Complete!"
echo "=============================================="
echo ""
echo "Function Name: $FUNCTION_NAME"
echo "Function ARN: $FUNCTION_ARN"
echo "Region: $REGION"
echo ""
echo "Next Steps:"
echo "  1. Configure Alexa skill endpoint: $FUNCTION_ARN"
echo "  2. Test in Lambda console"
echo "  3. Test in Alexa Developer Console"
echo ""

