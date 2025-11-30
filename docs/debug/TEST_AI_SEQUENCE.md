# Test AI Sequence - Step by Step

## ✅ Current Status

Your first test **succeeded** with **no "Access denied" errors**! This means:
- ✅ S3 read permissions: **WORKING**
- ✅ Lambda function: **WORKING**
- ✅ Basic functionality: **WORKING**

## 🎯 Goal: Test AI-Enhanced Feedback

To test AI, we need to complete the full flow:
1. Set up a habit
2. Complete the habit (triggers AI)

## 📋 Test Sequence

### Test 1: Select Habit
**File:** `lambda_test_full_flow.json`
**Purpose:** Select "stretch" habit and save to S3

**Steps:**
1. Lambda Console → Test tab
2. Create new test event: `SelectHabit`
3. Copy JSON from `lambda_test_full_flow.json`
4. **Important:** Use userId: `test-user-full-flow-789`
5. Run test

**Expected Result:**
- Response asking for time
- No "Access denied" errors
- Habit saved to S3

**Check Logs:**
- Should see successful save (no errors)
- If you see "Access denied" → S3 write still not working

---

### Test 2: Set Time
**File:** `lambda_test_set_time.json`
**Purpose:** Set habit time to 09:00

**Steps:**
1. Create new test event: `SetTime`
2. Copy JSON from `lambda_test_set_time.json`
3. **Important:** Use SAME userId: `test-user-full-flow-789`
4. Run test

**Expected Result:**
- Response confirming time set
- No errors

---

### Test 3: Complete Habit (AI Test!)
**File:** `lambda_test_complete_habit.json`
**Purpose:** Complete habit and trigger AI-enhanced feedback

**Steps:**
1. Edit existing test event or create new: `CompleteHabit`
2. Copy JSON from `lambda_test_complete_habit.json`
3. **Important:** Change userId to: `test-user-full-flow-789`
4. Run test

**Expected Result:**
- Response with completion message
- **AI-enhanced language** (if AI working):
  - Words like: "incredible", "amazing", "crushing", "momentum"
  - Longer, more personalized response
- No "Access denied" errors

**What to Look For:**
- Response length > 100 characters (AI makes it longer)
- AI-style words in response
- No S3 errors

---

## 🔍 Interpreting Results

### If All Tests Pass:
✅ **S3 permissions: WORKING**
✅ **Habits saving: WORKING**
✅ **AI: Should be working!**

### If Test 1 or 2 Fail with "Access denied":
❌ S3 write permissions still not working
⏳ Wait 2-3 more minutes for IAM propagation
🔄 Try again

### If Test 3 Works but No AI:
- Check CloudWatch logs for "AI service initialized"
- Verify `GEMINI_API_KEY` is set in Lambda environment
- Check logs for AI errors

## 📊 Quick Checklist

- [ ] Test 1: Select habit (should save)
- [ ] Test 2: Set time (should save)
- [ ] Test 3: Complete habit (should trigger AI)
- [ ] Check logs for AI initialization
- [ ] Verify AI-enhanced language in response

## 💡 Pro Tips

1. **Use Same User ID:** All 3 tests must use `test-user-full-flow-789` for data to persist
2. **Check Logs:** After each test, check CloudWatch logs for errors
3. **Wait Between Tests:** Give S3 a moment between tests (1-2 seconds)
4. **Check Response Length:** AI responses are typically longer (>100 chars)

## 🎯 Expected AI Response

**Without AI:**
> "Stretch done! Awesome! That's 1 days in a row."

**With AI:**
> "Stretch done! You're crushing it! 1 day of stretching - your body will thank you! Keep that momentum going!"

Look for:
- Longer responses
- More natural language
- Personalized encouragement
- Words like "crushing", "momentum", "incredible"

## 🚀 Ready to Test!

Start with Test 1, then Test 2, then Test 3. If all pass, AI should be working!

