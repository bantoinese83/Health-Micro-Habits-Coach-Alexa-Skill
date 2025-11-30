#!/bin/bash
# Grant Lambda creation permissions to IAM user
# Run this as account owner/admin

USER_NAME="bryan_antoine"
POLICY_NAME="lambda-developer-policy"
ACCOUNT_ID="207567764406"

echo "🔐 Granting Lambda Permissions"
echo "==============================="
echo ""

# Create policy
echo "Step 1: Creating IAM policy..."
if aws iam get-policy --policy-arn "arn:aws:iam::${ACCOUNT_ID}:policy/${POLICY_NAME}" &>/dev/null; then
    echo "Policy already exists, updating..."
    POLICY_ARN="arn:aws:iam::${ACCOUNT_ID}:policy/${POLICY_NAME}"
    aws iam create-policy-version \
        --policy-arn "$POLICY_ARN" \
        --policy-document file://lambda-dev-policy.json \
        --set-as-default > /dev/null
    echo "✅ Policy updated"
else
    POLICY_OUTPUT=$(aws iam create-policy \
        --policy-name "$POLICY_NAME" \
        --policy-document file://lambda-dev-policy.json 2>&1)
    
    if [ $? -eq 0 ]; then
        POLICY_ARN=$(echo "$POLICY_OUTPUT" | grep -oP '"Arn":\s*"\K[^"]+')
        echo "✅ Policy created: $POLICY_ARN"
    else
        echo "❌ Failed to create policy"
        echo "$POLICY_OUTPUT"
        exit 1
    fi
fi

echo ""

# Attach policy to user
echo "Step 2: Attaching policy to user..."
if aws iam attach-user-policy \
    --user-name "$USER_NAME" \
    --policy-arn "arn:aws:iam::${ACCOUNT_ID}:policy/${POLICY_NAME}" 2>&1; then
    echo "✅ Policy attached to user: $USER_NAME"
else
    echo "⚠️  Policy attachment result (may already be attached)"
fi

echo ""
echo "=============================================="
echo "✅ Permissions granted!"
echo "=============================================="
echo ""
echo "You can now create Lambda functions via CLI"
echo ""

