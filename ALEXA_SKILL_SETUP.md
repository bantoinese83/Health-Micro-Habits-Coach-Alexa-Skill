# Alexa Skill Setup Guide

## ✅ Lambda Function Status

Your Lambda function is **working perfectly!**
- ✅ Function: `alexa-habit-coach`
- ✅ ARN: `arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach`
- ✅ Handler: `lambda_function.lambda_handler`
- ✅ Runtime: Python 3.11
- ✅ Test successful - returns valid Alexa responses

## 🎯 Next: Configure Alexa Skill

### Step 1: Go to Alexa Developer Console

**URL:** https://developer.amazon.com/alexa/console/ask

### Step 2: Create or Open Skill

**If creating new skill:**
1. Click **"Create Skill"**
2. **Skill name:** `Health Micro-Habits Coach`
3. **Default language:** English (US)
4. **Choose a model:** Custom
5. **Choose a method:** Provision your own
6. Click **"Create skill"**

**If skill already exists:**
- Open your skill from the list

### Step 3: Configure Endpoint

1. Click **"Endpoint"** in left sidebar
2. Select **"AWS Lambda ARN"**
3. Paste your Function ARN:
   ```
   arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach
   ```
4. Select region: **US East (Ohio) - us-east-2**
5. Click **"Save Endpoints"**

**Important:** You may need to grant Alexa permission to invoke Lambda:
- If prompted, click **"Grant Permission"** or **"Allow"**
- This creates a resource policy automatically

### Step 4: Upload Interaction Model

1. Click **"Build"** tab
2. Click **"JSON Editor"** (under Interaction Model)
3. Open file: `skill-package/interactionModels/custom/en-US.json`
4. Copy **entire contents**
5. Paste into JSON Editor
6. Click **"Save Model"**
7. Click **"Build Model"** (wait for build to complete)

### Step 5: Configure Skill Information

1. Still in **"Build"** tab
2. Click **"Skill Information"** (left sidebar)
3. Update fields:
   - **Invocation Name:** `health micro habits coach`
   - **Skill Name:** `Health Micro-Habits Coach`
   - **One-line description:** `Track your daily health micro-habits with voice commands`
   - **Detailed description:** `Build healthy habits like stretching, drinking water, and taking eye breaks. Track your streaks and get personalized coaching.`
4. Click **"Save"**

### Step 6: Test in Developer Console

1. Click **"Test"** tab
2. Enable **"Test"** mode (toggle in top right)
3. Test these commands:

**Launch:**
```
open health micro habits coach
```

**Setup:**
```
start setup
I want stretch
2 PM
```

**Complete Habit:**
```
I did my stretch
```

**Check Progress:**
```
check my streaks
```

## ✅ Verification

You should see:
- ✅ Skill responds to launch
- ✅ Intents are recognized
- ✅ Responses are natural and clear
- ✅ No errors in logs

## 🔍 Troubleshooting

### "Skill endpoint is not reachable"
- Verify Function ARN is correct
- Check Lambda resource policy allows Alexa
- Ensure region matches (us-east-2)

### "Intent not recognized"
- Verify interaction model is built
- Check sample utterances match
- Ensure skill is in Development mode

### "Lambda function error"
- Check CloudWatch logs in Lambda console
- Verify IAM role has S3 permissions
- Check handler name is correct

## 📋 Quick Checklist

- [ ] Skill created/opened
- [ ] Endpoint configured with Lambda ARN
- [ ] Interaction model uploaded and built
- [ ] Invocation name set: `health micro habits coach`
- [ ] Test mode enabled
- [ ] Launch intent works
- [ ] Other intents work

## 🎉 Success!

Once testing works in Developer Console:
1. Test on real Alexa device (optional)
2. Submit for certification (when ready)
3. Publish to Alexa Skills Store

**You're ready to test!** 🚀

