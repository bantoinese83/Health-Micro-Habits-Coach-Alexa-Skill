# Lambda Test Event Instructions

## 📋 Test Events Created

I've created two test events for you:

1. **`lambda_test_event.json`** - Simple LaunchRequest (opens the skill)
2. **`lambda_test_complete_habit.json`** - CompleteHabitIntent (tests habit completion with AI)

## 🚀 How to Use in Lambda Console

### Step 1: Open Lambda Function
1. Go to: https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions/alexa-habit-coach
2. Click on the function: `alexa-habit-coach`

### Step 2: Create Test Event
1. Click the **"Test"** tab
2. Click **"Create new test event"** (or **"Edit test event"** if one exists)
3. Select **"Create new event"**
4. Event name: `AlexaLaunchRequest` (or any name you prefer)
5. **Delete** the default JSON
6. **Copy and paste** the contents of `lambda_test_event.json`
7. Click **"Save"**

### Step 3: Run Test
1. Click **"Test"** button
2. Wait for execution to complete
3. Check the **"Execution result"** panel

### Step 4: Check Results
Look for:
- ✅ **Response** - Should show Alexa response with `outputSpeech`
- ✅ **Logs** - Check for any errors (especially S3 permission errors)
- ✅ **Duration** - Should complete quickly (< 1 second)

## 🧪 Test Event 1: LaunchRequest

**Purpose:** Tests basic skill launch and S3 read permissions

**Expected Result:**
- Response with welcome message
- No "Access denied" errors in logs
- Should load user data (or create default)

**What to Check:**
- Response contains welcome message
- No S3 errors in logs
- Execution succeeded

## 🧪 Test Event 2: CompleteHabitIntent

**Purpose:** Tests habit completion and AI-enhanced feedback

**To Use:**
1. Create another test event named `CompleteHabit`
2. Use JSON from `lambda_test_complete_habit.json`
3. Run test

**Expected Result (if S3 works):**
- Response about completing stretch habit
- AI-enhanced feedback (if AI is working)
- No "Access denied" errors

**What to Check:**
- Response mentions "stretch" or "done"
- AI-enhanced language (if AI active)
- No S3 permission errors

## 🔍 What to Look For

### ✅ Success Indicators:
- Response shows `outputSpeech` with text
- Execution succeeded (green checkmark)
- No errors in logs
- Duration < 1 second

### ❌ Error Indicators:
- `AccessDenied` in logs → S3 permissions still not working
- `NoSuchKey` → OK (new user, no data yet)
- `Timeout` → Lambda timeout issue
- `Error` → Check error message

## 📊 Interpreting Results

### If Test 1 Works:
- ✅ Lambda function is working
- ✅ Basic permissions OK
- ✅ Can proceed to test habit completion

### If Test 1 Fails with S3 Error:
- ❌ S3 permissions still not propagated
- ⏳ Wait 2-3 more minutes
- 🔄 Try again

### If Test 2 Works:
- ✅ S3 permissions working
- ✅ Habits can be saved
- ✅ AI can be tested

## 💡 Pro Tips

1. **Check Logs Tab:** After running test, click "Logs" to see CloudWatch logs
2. **Multiple Tests:** Run test multiple times to see if permissions propagate
3. **Check Execution Role:** Verify role name matches: `alexa-habit-coach-role-onry372i`
4. **Wait for Propagation:** IAM changes can take 1-5 minutes

## 🎯 Quick Test Checklist

- [ ] Open Lambda Console
- [ ] Go to Test tab
- [ ] Create test event with `lambda_test_event.json`
- [ ] Run test
- [ ] Check response
- [ ] Check logs for errors
- [ ] If successful, test `lambda_test_complete_habit.json`

## 📝 Next Steps After Testing

**If tests pass:**
1. ✅ S3 permissions are working
2. ✅ Test AI with habit completion
3. ✅ Verify AI-enhanced feedback

**If tests fail:**
1. Check CloudWatch logs for specific errors
2. Verify IAM policy was saved correctly
3. Wait 2-3 more minutes for propagation
4. Try again

