# Next Steps After Lambda Creation

## ✅ What's Done

- ✅ Lambda function created: `alexa-habit-coach`
- ✅ Code uploaded (28.3 MB)
- ✅ Handler configured: `lambda_function.lambda_handler`
- ✅ Runtime: Python 3.11
- ✅ Function ARN: `arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach`

## 🎯 Next Steps

### Step 1: Test Lambda Function (2 minutes)

**In Lambda Console:**
1. Click **"Test"** tab
2. Click **"Create new test event"**
3. Event name: `test-launch`
4. Use this JSON:

```json
{
  "version": "1.0",
  "session": {
    "sessionId": "test-session",
    "application": {"applicationId": "test-app"},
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

5. Click **"Save"**
6. Click **"Test"** button
7. ✅ Should see successful response with `outputSpeech`

**Or test via CLI:**
```bash
python tests/test_lambda_deployed.py
```

### Step 2: Configure Alexa Skill (5 minutes)

1. **Go to Alexa Developer Console:**
   - https://developer.amazon.com/alexa/console/ask

2. **Open/Create Your Skill:**
   - If you have a skill, open it
   - If not, create new skill:
     - Name: "Health Micro-Habits Coach"
     - Language: English (US)
     - Model: Custom
     - Hosting: AWS Lambda

3. **Set Endpoint:**
   - Go to **"Endpoint"** section
   - Select **"AWS Lambda ARN"**
   - Paste your Function ARN:
     ```
     arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach
     ```
   - Click **"Save Endpoints"**

4. **Upload Interaction Model:**
   - Go to **"Interaction Model"** → **"JSON Editor"**
   - Copy contents from: `skill-package/interactionModels/custom/en-US.json`
   - Paste into JSON Editor
   - Click **"Save Model"**
   - Click **"Build Model"**

5. **Configure Skill Manifest:**
   - Go to **"Build"** tab → **"Skill Information"**
   - Update from: `skill-package/skill.json`
   - Set invocation name: "health micro habits coach"

### Step 3: Test in Developer Console (2 minutes)

1. **Enable Testing:**
   - Click **"Test"** tab
   - Enable **"Test"** mode (toggle in top right)

2. **Test Launch:**
   - Type: `open health micro habits coach`
   - Should hear welcome message

3. **Test Intents:**
   - `start setup`
   - `I want stretch`
   - `2 PM`
   - `I did my stretch`
   - `check my streaks`

### Step 4: Test on Real Device (Optional)

1. **Enable for Testing:**
   - Skill must be in Development mode
   - Device must use same Amazon account

2. **Test:**
   ```
   "Alexa, open health micro habits coach"
   "Alexa, start setup"
   "Alexa, I did my stretch"
   ```

## 🔍 Verification Checklist

- [ ] Lambda function responds to test events
- [ ] Alexa skill endpoint configured
- [ ] Interaction model uploaded
- [ ] Skill builds successfully
- [ ] Test in Developer Console works
- [ ] (Optional) Test on real device works

## 🐛 Troubleshooting

### Lambda Test Fails
- Check CloudWatch logs for errors
- Verify handler is: `lambda_function.lambda_handler`
- Check IAM role has S3 permissions

### Skill Can't Invoke Lambda
- Verify Function ARN is correct
- Check Lambda resource policy allows Alexa
- Verify region matches (us-east-2)

### Intents Not Recognized
- Verify interaction model is built
- Check sample utterances match
- Ensure skill is in Development mode

## 📊 Function Details

- **Function ARN:** `arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach`
- **Region:** us-east-2
- **Runtime:** Python 3.11
- **Handler:** `lambda_function.lambda_handler`
- **Timeout:** 10 seconds (recommended)
- **Memory:** 512 MB (recommended)

## 🎉 Success Indicators

✅ Lambda test returns valid Alexa response  
✅ Skill builds without errors  
✅ Test in Developer Console works  
✅ Can launch skill successfully  

## 📚 Resources

- **Lambda Console:** https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions/alexa-habit-coach
- **Developer Console:** https://developer.amazon.com/alexa/console/ask
- **Testing Guide:** `docs/TESTING.md`

**You're almost there!** Just configure the Alexa skill endpoint and test! 🚀

