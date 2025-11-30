# Fix S3 Permissions for Lambda

## ❌ Current Issue

Lambda role is missing S3 permissions:
- ❌ `s3:ListBucket` - needed to check if objects exist
- ❌ `s3:PutObject` - needed to save user data

**Error in logs:**
```
Access denied to S3 bucket 'alexa-habit-coach-data'. 
Check Lambda execution role has s3:PutObject permission.
```

## 🔧 Fix via AWS Console

### Step 1: Go to IAM Console
1. Open: https://console.aws.amazon.com/iam/
2. Click **"Roles"** in left sidebar
3. Search for: `alexa-habit-coach-role-onry372i`
4. Click on the role name

### Step 2: Add S3 Permissions

**Option A: Add Inline Policy (Recommended)**

1. Click **"Add permissions"** → **"Create inline policy"**
2. Click **"JSON"** tab
3. Paste this policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3FullAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::alexa-habit-coach-data",
        "arn:aws:s3:::alexa-habit-coach-data/*"
      ]
    }
  ]
}
```

4. Click **"Next"**
5. Name: `S3HabitCoachAccess`
6. Click **"Create policy"**

**Option B: Update Existing Policy**

If you already have an S3 policy:
1. Find the policy in the role
2. Click **"Edit"**
3. Add these actions:
   - `s3:ListBucket` (for bucket)
   - `s3:PutObject` (for objects)
   - `s3:GetObject` (for reading)
   - `s3:DeleteObject` (for cleanup)
4. Ensure resources include:
   - `arn:aws:s3:::alexa-habit-coach-data` (for ListBucket)
   - `arn:aws:s3:::alexa-habit-coach-data/*` (for object operations)
5. Save

## ✅ Verify Permissions

After adding permissions, test again:

```bash
python3 test_ai_comprehensive.py
```

**Expected:**
- ✅ No "Access denied" errors
- ✅ Habits save successfully
- ✅ Can complete habits
- ✅ AI feedback works

## 📋 Required Permissions Summary

| Permission | Resource | Purpose |
|------------|----------|---------|
| `s3:ListBucket` | `arn:aws:s3:::alexa-habit-coach-data` | Check if user data exists |
| `s3:GetObject` | `arn:aws:s3:::alexa-habit-coach-data/*` | Load user data |
| `s3:PutObject` | `arn:aws:s3:::alexa-habit-coach-data/*` | Save user data |
| `s3:DeleteObject` | `arn:aws:s3:::alexa-habit-coach-data/*` | Clean up old data |

## 🎯 Quick Test After Fix

Once permissions are fixed, run:

```bash
python3 test_ai_comprehensive.py
```

You should see:
- ✅ "Habit selected" with confirmation
- ✅ "Time set successfully"
- ✅ AI-enhanced feedback when completing habit
- ✅ No "Access denied" errors in logs

