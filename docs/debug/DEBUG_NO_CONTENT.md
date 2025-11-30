# Debug "No Content" Error

## Common Causes

1. **Interaction model not built**
2. **Intents not matching**
3. **Lambda function errors**
4. **Endpoint configuration issue**

## Step-by-Step Debugging

### Step 1: Check Interaction Model

1. **Go to Build tab:**
   - Click "Build" in Developer Console
   - Check if model shows "Built" status
   - If not, click "Build Model"

2. **Verify JSON is uploaded:**
   - Click "JSON Editor"
   - Should see your intents and slots
   - If empty, paste from `skill-package/interactionModels/custom/en-US.json`

### Step 2: Check Lambda Logs

1. **Go to Lambda Console:**
   - https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions/alexa-habit-coach

2. **View Logs:**
   - Click "Monitor" tab
   - Click "View logs in CloudWatch"
   - Check recent invocations
   - Look for errors

### Step 3: Test Lambda Directly

1. **In Lambda Console:**
   - Click "Test" tab
   - Create test event with this JSON:

```json
{
  "version": "1.0",
  "session": {
    "sessionId": "test",
    "application": {"applicationId": "amzn1.ask.skill.26472976-a90d-4670-9454-1041907540fc"},
    "user": {"userId": "test-user"},
    "new": true
  },
  "request": {
    "type": "LaunchRequest",
    "requestId": "test",
    "timestamp": "2025-01-01T00:00:00Z",
    "locale": "en-US"
  }
}
```

2. **Run test:**
   - Click "Test"
   - Should see response with `outputSpeech`

### Step 4: Check Test Mode Settings

In Developer Console Test tab:
- ✅ "Skill I/O" should be checked
- ✅ Test mode should be "Development"
- ✅ Language should be "English (US)"

### Step 5: Try Manual JSON

1. **In Test tab:**
   - Click "Manual JSON" tab
   - Use this JSON:

```json
{
  "version": "1.0",
  "session": {
    "sessionId": "test",
    "application": {"applicationId": "amzn1.ask.skill.26472976-a90d-4670-9454-1041907540fc"},
    "user": {"userId": "test-user"},
    "new": true
  },
  "request": {
    "type": "LaunchRequest",
    "requestId": "test",
    "timestamp": "2025-01-01T00:00:00Z",
    "locale": "en-US"
  }
}
```

2. **Send request:**
   - Should see response in JSON Output

### Step 6: Check Endpoint Configuration

1. **Go to Endpoint tab:**
   - Verify ARN is correct
   - Should be: `arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach`
   - Region should match

2. **Check Permissions:**
   - Lambda → Configuration → Triggers
   - Should see "Alexa Skills Kit" trigger
   - Skill ID should match

## Quick Fixes

### Fix 1: Rebuild Interaction Model
- Build tab → Build Model
- Wait for "Build successful"

### Fix 2: Check Invocation Name
- Build tab → Skill Information
- Invocation: `health micro habits coach`
- Must match exactly

### Fix 3: Verify Lambda Response Format
- Lambda must return valid Alexa response
- Check CloudWatch logs for errors

### Fix 4: Test with Exact Phrases
Try these exact phrases:
- `open health micro habits coach`
- `launch health micro habits coach`
- `start health micro habits coach`

## Common Issues

### "No Content" but mic works
- Interaction model not built
- Intents don't match what you're saying
- Lambda returning error

### Lambda logs show errors
- Check S3 permissions
- Check handler name
- Check code syntax

### Skill I/O shows nothing
- Endpoint not configured
- Lambda permission missing
- Region mismatch

## Debug Commands

```bash
# Check Lambda function
aws lambda get-function --function-name alexa-habit-coach --region us-east-2

# Check Lambda logs
aws logs tail /aws/lambda/alexa-habit-coach --follow --region us-east-2

# Test Lambda directly
python tests/test_lambda_deployed.py
```

## What to Check First

1. ✅ Interaction model built?
2. ✅ Invocation name correct?
3. ✅ Lambda test works?
4. ✅ CloudWatch logs show requests?
5. ✅ Endpoint ARN correct?

**Start with Step 1 - rebuild the interaction model!**

