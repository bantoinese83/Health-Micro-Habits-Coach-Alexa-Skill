#!/bin/bash
# Complete AWS Setup for Alexa Habit Coach Skill
# Run this as AWS account owner to set up all required permissions

set -e

BUCKET_NAME="alexa-habit-coach-data"
REGION="us-east-2"
ROLE_NAME="alexa-habit-coach-lambda-role"
POLICY_NAME="alexa-habit-coach-policy"

echo "🚀 Setting up AWS Resources for Alexa Habit Coach"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Step 1: Verify S3 Bucket
echo "Step 1: Checking S3 Bucket..."
if aws s3api head-bucket --bucket "$BUCKET_NAME" 2>/dev/null; then
    echo -e "${GREEN}✅ Bucket '$BUCKET_NAME' exists${NC}"
else
    echo -e "${YELLOW}⚠️  Bucket doesn't exist, creating...${NC}"
    if aws s3 mb "s3://$BUCKET_NAME" --region "$REGION"; then
        echo -e "${GREEN}✅ Bucket created${NC}"
    else
        echo -e "${RED}❌ Failed to create bucket${NC}"
        exit 1
    fi
fi
echo ""

# Step 2: Create IAM Policy
echo "Step 2: Creating IAM Policy..."
POLICY_ARN=""
if aws iam get-policy --policy-arn "arn:aws:iam::$(aws sts get-caller-identity --query Account --output text):policy/$POLICY_NAME" 2>/dev/null; then
    echo -e "${YELLOW}⚠️  Policy already exists, updating...${NC}"
    POLICY_ARN="arn:aws:iam::$(aws sts get-caller-identity --query Account --output text):policy/$POLICY_NAME"
    # Create new policy version
    aws iam create-policy-version \
        --policy-arn "$POLICY_ARN" \
        --policy-document file://iam-policy.json \
        --set-as-default > /dev/null
    echo -e "${GREEN}✅ Policy updated${NC}"
else
    POLICY_OUTPUT=$(aws iam create-policy \
        --policy-name "$POLICY_NAME" \
        --policy-document file://iam-policy.json \
        2>&1)
    
    if [ $? -eq 0 ]; then
        POLICY_ARN=$(echo "$POLICY_OUTPUT" | grep -oP '"Arn":\s*"\K[^"]+')
        echo -e "${GREEN}✅ Policy created: $POLICY_ARN${NC}"
    else
        echo -e "${RED}❌ Failed to create policy${NC}"
        echo "$POLICY_OUTPUT"
        exit 1
    fi
fi
echo ""

# Step 3: Create IAM Role for Lambda
echo "Step 3: Creating Lambda Execution Role..."

# Trust policy for Lambda
cat > /tmp/trust-policy.json <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "lambda.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
EOF

if aws iam get-role --role-name "$ROLE_NAME" 2>/dev/null; then
    echo -e "${YELLOW}⚠️  Role already exists${NC}"
else
    if aws iam create-role \
        --role-name "$ROLE_NAME" \
        --assume-role-policy-document file:///tmp/trust-policy.json > /dev/null; then
        echo -e "${GREEN}✅ Role created${NC}"
    else
        echo -e "${RED}❌ Failed to create role${NC}"
        exit 1
    fi
fi

# Attach policies to role
echo "Attaching policies to role..."

# Attach our custom policy
aws iam attach-role-policy \
    --role-name "$ROLE_NAME" \
    --policy-arn "$POLICY_ARN" 2>/dev/null || echo -e "${YELLOW}⚠️  Policy already attached${NC}"

# Attach AWS managed policy for Lambda basic execution
aws iam attach-role-policy \
    --role-name "$ROLE_NAME" \
    --policy-arn "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole" 2>/dev/null || echo -e "${YELLOW}⚠️  Basic execution policy already attached${NC}"

echo -e "${GREEN}✅ Policies attached${NC}"
echo ""

# Step 4: Get Role ARN
ROLE_ARN=$(aws iam get-role --role-name "$ROLE_NAME" --query 'Role.Arn' --output text)
echo -e "${GREEN}✅ Lambda Role ARN: $ROLE_ARN${NC}"
echo ""

# Step 5: Summary
echo "================================================"
echo -e "${GREEN}✅ Setup Complete!${NC}"
echo "================================================"
echo ""
echo "Resources created:"
echo "  📦 S3 Bucket: $BUCKET_NAME"
echo "  🔐 IAM Policy: $POLICY_NAME"
echo "  👤 IAM Role: $ROLE_NAME"
echo "  🔗 Role ARN: $ROLE_ARN"
echo ""
echo "Next Steps:"
echo "  1. Use Role ARN when creating Lambda function:"
echo "     $ROLE_ARN"
echo "  2. Deploy your Lambda function"
echo "  3. Test in Alexa Developer Console"
echo ""
echo "To verify setup:"
echo "  aws iam get-role --role-name $ROLE_NAME"
echo "  aws s3 ls s3://$BUCKET_NAME/"
echo ""

# Cleanup
rm -f /tmp/trust-policy.json

