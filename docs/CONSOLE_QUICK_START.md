# Quick Start: Create Lambda via Console

## ⚡ Fastest Method (2 Minutes)

Your deployment package is ready! Just upload it via console.

## Step-by-Step

### 1. Open Lambda Console
**Direct Link:** https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions

### 2. Create Function
- Click **"Create function"** (orange button, top right)
- Select **"Author from scratch"**
- **Function name:** `alexa-habit-coach`
- **Runtime:** `Python 3.11`
- **Architecture:** `x86_64`
- **Change default execution role:** ✅ Check this
- **Use an existing role:** Select `alexa-habit-coach-lambda-role`
- Click **"Create function"**

### 3. Upload Code
- Scroll down to **"Code source"** section
- Click **"Upload from"** dropdown
- Select **".zip file"**
- Click **"Upload"** button
- Select file: `lambda-deployment.zip` (in this project directory)
- Wait for upload (28 MB, may take 30 seconds)
- Click **"Save"** (top right)

### 4. Configure Handler
- In **"Runtime settings"** section
- Click **"Edit"**
- **Handler:** `lambda_function.lambda_handler`
- Click **"Save"**

### 5. Set Timeout & Memory
- Click **"Configuration"** tab
- Click **"General configuration"**
- Click **"Edit"**
- **Timeout:** `10` seconds
- **Memory:** `512` MB
- Click **"Save"**

### 6. Test!
- Click **"Test"** tab
- Click **"Create new test event"**
- Event name: `test-launch`
- Use this JSON:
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
- Click **"Save"**
- Click **"Test"** button
- Check results!

## ✅ Success Indicators

- Function shows "Active" status
- Test returns response with `outputSpeech`
- No errors in execution results
- Logs show successful execution

## After Success

1. **Copy Function ARN** (top of page)
2. **Configure Alexa skill** to use this ARN
3. **Test in Developer Console**

## Troubleshooting

### "Handler not found"
- Check handler is exactly: `lambda_function.lambda_handler`
- Ensure `lambda_function.py` is in the zip

### "Module not found"
- All dependencies should be in the zip
- Try re-running `./deploy_lambda.sh` to rebuild package

### "Access denied"
- Check role is: `alexa-habit-coach-lambda-role`
- Verify role has S3 permissions

## Next Steps

After Lambda is working:
1. Get Function ARN
2. Configure Alexa skill endpoint
3. Test in Developer Console
4. Deploy to production

**You're ready!** 🎉

