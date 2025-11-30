#!/bin/bash
# Setup S3 Bucket for Alexa Habit Coach

BUCKET_NAME="alexa-habit-coach-data"
REGION="us-east-2"

echo "🚀 Setting up S3 bucket for Alexa Habit Coach"
echo "=============================================="
echo ""

# Check if bucket exists
echo "Checking if bucket exists..."
if aws s3api head-bucket --bucket "$BUCKET_NAME" 2>/dev/null; then
    echo "✅ Bucket '$BUCKET_NAME' already exists!"
    exit 0
fi

echo "❌ Bucket '$BUCKET_NAME' does not exist."
echo ""

# Try to create bucket
echo "Attempting to create bucket..."
if aws s3 mb "s3://$BUCKET_NAME" --region "$REGION" 2>/dev/null; then
    echo "✅ Bucket '$BUCKET_NAME' created successfully!"
    echo ""
    echo "Setting up bucket configuration..."
    
    # Enable versioning (optional)
    aws s3api put-bucket-versioning \
        --bucket "$BUCKET_NAME" \
        --versioning-configuration Status=Enabled 2>/dev/null || true
    
    echo "✅ Setup complete!"
else
    echo "❌ Failed to create bucket automatically."
    echo ""
    echo "📋 Manual Setup Instructions:"
    echo "============================"
    echo ""
    echo "Option 1: AWS Console"
    echo "1. Go to: https://s3.console.aws.amazon.com/s3/buckets"
    echo "2. Click 'Create bucket'"
    echo "3. Bucket name: $BUCKET_NAME"
    echo "4. Region: $REGION"
    echo "5. Click 'Create bucket'"
    echo ""
    echo "Option 2: AWS CLI (with proper permissions)"
    echo "  aws s3 mb s3://$BUCKET_NAME --region $REGION"
    echo ""
    echo "Option 3: Ask your AWS administrator to create the bucket"
    echo ""
    echo "After creating the bucket, ensure your Lambda execution role has:"
    echo "  - s3:GetObject permission on arn:aws:s3:::$BUCKET_NAME/*"
    echo "  - s3:PutObject permission on arn:aws:s3:::$BUCKET_NAME/*"
    echo ""
    exit 1
fi

