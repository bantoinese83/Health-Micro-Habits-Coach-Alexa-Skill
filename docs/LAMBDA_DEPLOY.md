# Lambda Function Deployment Guide

## Deployment Package Ready! ✅

The deployment package has been created: `lambda-deployment.zip`

## Create Lambda Function via Console

Since you have console access, follow these steps:

### Step 1: Go to Lambda Console
**URL:** https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions

### Step 2: Create Function
1. Click **"Create function"**
2. Select **"Author from scratch"**
3. **Function name:** `alexa-habit-coach`
4. **Runtime:** Python 3.11
5. **Architecture:** x86_64
6. **Execution role:** Use existing role
7. **Role:** Select `alexa-habit-coach-lambda-role`
8. Click **"Create function"**

### Step 3: Configure Function
1. **Handler:** `lambda_function.lambda_handler`
2. **Timeout:** 10 seconds
3. **Memory:** 512 MB

### Step 4: Upload Code
1. Scroll to **"Code source"** section
2. Click **"Upload from"** → **".zip file"**
3. Click **"Upload"**
4. Select `lambda-deployment.zip` from this directory
5. Click **"Save"**

### Step 5: Test Function
1. Click **"Test"** tab
2. Create a test event (or use the sample)
3. Click **"Test"**
4. Check results

## Function Details

- **Function Name:** `alexa-habit-coach`
- **Runtime:** Python 3.11
- **Handler:** `lambda_function.lambda_handler`
- **Role:** `alexa-habit-coach-lambda-role`
- **Timeout:** 10 seconds
- **Memory:** 512 MB
- **Region:** us-east-2

## Environment Variables (Optional)

If using AI features, add these in Configuration → Environment variables:
- `GEMINI_API_KEY` = your-key
- `AI_PROVIDER` = `gemini`

## After Deployment

1. **Copy Function ARN** (you'll need it for Alexa skill)
2. **Test the function** in Lambda console
3. **Configure Alexa skill** to use this function
4. **Test in Developer Console**

## Quick Test

After uploading, test with this event:

```json
{
  "version": "1.0",
  "session": {
    "sessionId": "test",
    "application": {"applicationId": "test"},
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

## Troubleshooting

### "Access Denied" Error
- Use AWS Console instead of CLI
- Ensure you're logged in as account owner

### "Handler not found"
- Check handler is: `lambda_function.lambda_handler`
- Ensure `lambda_function.py` is in the zip

### "Module not found"
- Ensure all dependencies are in the zip
- Check `requirements.txt` packages are included

## Next Steps

After Lambda is created:
1. Get Function ARN
2. Configure Alexa skill endpoint
3. Test in Developer Console
4. Test on real device

**You're almost there!** 🚀

