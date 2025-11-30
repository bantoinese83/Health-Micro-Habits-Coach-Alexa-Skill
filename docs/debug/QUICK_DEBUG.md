# Quick Debug Guide - "No Content" Error

## 🔍 Most Likely Issues

### Issue 1: Interaction Model Not Built (90% of cases)

**Fix:**
1. Go to **Build** tab
2. Click **"Build Model"** button
3. Wait for "Build successful" message
4. Try testing again

### Issue 2: Wrong Invocation Name

**Check:**
- Build tab → Skill Information
- Invocation name must be: `health micro habits coach`
- Try saying: `open health micro habits coach`

### Issue 3: Lambda Function Error

**Check CloudWatch Logs:**
1. Lambda Console → Monitor → View logs
2. Look for recent errors
3. Check if S3 access is working

## 🚀 Quick Fix Steps

### Step 1: Rebuild Model (Do This First!)
```
Build tab → Build Model → Wait for success
```

### Step 2: Test with Exact Phrase
```
Type: "open health micro habits coach"
```

### Step 3: Check Lambda Logs
```
Lambda Console → Monitor → View logs in CloudWatch
```

### Step 4: Test Lambda Directly
```
Lambda Console → Test tab → Create test event → Run
```

## 📋 Checklist

- [ ] Interaction model is built (not just saved)
- [ ] Invocation name is: `health micro habits coach`
- [ ] Test mode is enabled
- [ ] Lambda function test works
- [ ] CloudWatch logs show requests
- [ ] No errors in Lambda logs

## 🎯 Try This First

**In Developer Console:**
1. **Build tab** → Click **"Build Model"**
2. Wait for "Build successful"
3. **Test tab** → Type: `open health micro habits coach`
4. Should work now!

**If still "No Content":**
- Check Lambda logs for errors
- Verify endpoint ARN is correct
- Test Lambda function directly

