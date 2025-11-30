# Debug "No Content" When Model is Built

## ✅ Model is Built (Good!)

Since your model built successfully, the issue is likely:

1. **Lambda function errors**
2. **Endpoint configuration**
3. **Invocation name mismatch**
4. **Lambda response format**

## 🔍 Debug Steps

### Step 1: Check Lambda Logs (Most Important!)

**In Lambda Console:**
1. Go to: https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions/alexa-habit-coach
2. Click **"Monitor"** tab
3. Click **"View logs in CloudWatch"**
4. Look for recent invocations
5. Check for errors (red text)

**What to look for:**
- ✅ Requests coming in from Alexa
- ❌ Error messages
- ❌ S3 access denied
- ❌ Handler errors

### Step 2: Test Lambda Directly

**In Lambda Console:**
1. Click **"Test"** tab
2. Create test event (if not exists)
3. Use this JSON:

```json
{
  "version": "1.0",
  "session": {
    "sessionId": "test-session",
    "application": {"applicationId": "amzn1.ask.skill.26472976-a90d-4670-9454-1041907540fc"},
    "user": {"userId": "test-user-123"},
    "new": true
  },
  "request": {
    "type": "LaunchRequest",
    "requestId": "test-request",
    "timestamp": "2025-01-01T00:00:00Z",
    "locale": "en-US"
  }
}
```

4. Click **"Test"**
5. **Should see:** Response with `outputSpeech` text
6. **If error:** Check the error message

### Step 3: Check Endpoint Configuration

**In Developer Console:**
1. Go to **"Endpoint"** tab
2. Verify:
   - ✅ ARN: `arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach`
   - ✅ Region: US East (Ohio) - us-east-2
   - ✅ Shows "Connected" or similar

### Step 4: Check Invocation Name

**In Developer Console:**
1. **Build** tab → **Skill Information**
2. **Invocation name:** Must be exactly `health micro habits coach`
3. Try saying: `open health micro habits coach`

### Step 5: Try Manual JSON Test

**In Developer Console Test tab:**
1. Click **"Manual JSON"** tab
2. Paste this JSON:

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

3. Click **"Ask Health Micro-Habits Coach"**
4. Check **JSON Output** panel
5. Should see response with `outputSpeech`

## 🐛 Common Issues

### Issue 1: Lambda Function Error

**Symptoms:**
- CloudWatch logs show errors
- Lambda test fails
- S3 access denied

**Fix:**
- Check IAM role has S3 permissions
- Verify bucket name: `alexa-habit-coach-data`
- Check handler name: `lambda_function.lambda_handler`

### Issue 2: No Requests Reaching Lambda

**Symptoms:**
- CloudWatch logs empty
- No invocations shown

**Fix:**
- Check endpoint ARN is correct
- Verify Alexa trigger is added
- Check region matches

### Issue 3: Wrong Response Format

**Symptoms:**
- Lambda returns response but skill shows "No Content"

**Fix:**
- Response must have `outputSpeech` field
- Check Lambda code returns correct format

## 📊 What to Check

1. **Lambda Logs:** Are requests coming in?
2. **Lambda Test:** Does direct test work?
3. **Endpoint:** Is ARN correct?
4. **Invocation:** Try exact phrase
5. **Manual JSON:** Does it work?

## 🎯 Quick Test

**Try this in Test tab:**
1. Type: `open health micro habits coach`
2. Check JSON Output panel
3. Look for error messages
4. Check if request reached Lambda

**Most likely:** Check Lambda CloudWatch logs first - that will show the exact error!

