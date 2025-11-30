# S3 Permissions Status Check

## 🔍 Current Issue

Habits are still not saving. The test shows:
```
Response: "Stretch isn't set up yet. Say 'start setup' to configure your reminders."
```

This means the Lambda function cannot save data to S3.

## 📋 What to Check

### 1. Verify Policy Was Updated

Check if the policy includes ALL required actions:

**Required Actions:**
- ✅ `s3:ListBucket` (for checking if data exists)
- ✅ `s3:GetObject` (for reading data)
- ❓ `s3:PutObject` (for saving data) ← **CRITICAL**
- ❓ `s3:DeleteObject` (for cleanup)

**Required Resources:**
- `arn:aws:s3:::alexa-habit-coach-data` (for ListBucket)
- `arn:aws:s3:::alexa-habit-coach-data/*` (for object operations)

### 2. Check Recent Logs

Look for these errors in CloudWatch:
- `AccessDenied` - Permission denied
- `s3:PutObject` - Missing PutObject permission
- `s3:ListBucket` - Missing ListBucket permission

### 3. Verify Policy Propagation

After updating the policy:
- Wait 1-2 minutes for IAM changes to propagate
- Test again
- Check if errors persist

## 🔧 Quick Fix Steps

### Step 1: Verify Current Policy

Run this to see current policy:
```bash
aws iam get-role-policy \
  --role-name alexa-habit-coach-role-onry372i \
  --policy-name S3ListBucketPolicy
```

### Step 2: Update Policy (if needed)

If policy is missing `s3:PutObject`:

1. **IAM Console** → Roles → `alexa-habit-coach-role-onry372i`
2. Find `S3ListBucketPolicy`
3. Click **"Edit"**
4. Replace with complete policy (see `update_s3_policy.json`)
5. **Save**

### Step 3: Wait & Test

1. Wait 1-2 minutes
2. Run: `python3 test_ai_comprehensive.py`
3. Check logs for errors

## ✅ Expected After Fix

When permissions are correct:
- ✅ No "Access denied" errors
- ✅ Habits save successfully
- ✅ Can complete habits
- ✅ AI feedback works

## 🎯 Current Status

- ❌ Habits not saving
- ❌ S3 PutObject likely missing
- ⏳ Waiting for policy update/verification

