#!/bin/bash
# Add Alexa skill permission to Lambda function

FUNCTION_NAME="alexa-habit-coach"
SKILL_ID="amzn1.ask.skill.26472976-a90d-4670-9454-1041907540fc"
REGION="us-east-2"

echo "🔐 Adding Alexa Skill Permission to Lambda"
echo "============================================"
echo ""
echo "Function: $FUNCTION_NAME"
echo "Skill ID: $SKILL_ID"
echo "Region: $REGION"
echo ""

# Add permission for Alexa to invoke Lambda
echo "Adding permission..."
aws lambda add-permission \
    --function-name "$FUNCTION_NAME" \
    --statement-id "alexa-skill-access" \
    --action "lambda:InvokeFunction" \
    --principal "alexa-appkit.amazon.com" \
    --region "$REGION" \
    2>&1

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Permission added successfully!"
    echo ""
    echo "Now try saving the endpoint in Alexa Developer Console again."
else
    echo ""
    echo "⚠️  Note: Permission might already exist (that's OK)"
    echo ""
    echo "If error persists, try:"
    echo "  1. Check Lambda function exists"
    echo "  2. Verify you have permissions"
    echo "  3. Try granting permission via AWS Console"
fi

echo ""

