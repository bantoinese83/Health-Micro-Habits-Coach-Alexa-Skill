# AWS Console Setup Guide (For Account Owner)

Since you have full console access, here's the easiest way to set everything up:

## Step 1: Create S3 Bucket (Console)

1. **Go to S3 Console:**
   - https://s3.console.aws.amazon.com/s3/buckets?region=us-east-2

2. **Create Bucket:**
   - Click **"Create bucket"**
   - **Bucket name:** `alexa-habit-coach-data`
   - **AWS Region:** `us-east-2` (Ohio)
   - **Object Ownership:** ACLs disabled (recommended)
   - **Block Public Access:** Keep all settings enabled
   - Click **"Create bucket"**

✅ **Done!** Bucket is ready.

---

## Step 2: Create IAM Policy (Console)

1. **Go to IAM Policies:**
   - https://console.aws.amazon.com/iam/home#/policies

2. **Create Policy:**
   - Click **"Create policy"**
   - Click **"JSON"** tab
   - **Delete** the default JSON
   - **Copy and paste** the entire contents of `iam-policy.json` from this project
   - Click **"Next"**

3. **Review:**
   - **Policy name:** `alexa-habit-coach-policy`
   - **Description:** `Full access for Alexa Habit Coach skill - S3 and CloudWatch`
   - Click **"Create policy"**

✅ **Done!** Policy is ready.

---

## Step 3: Create Lambda Execution Role (Console)

1. **Go to IAM Roles:**
   - https://console.aws.amazon.com/iam/home#/roles

2. **Create Role:**
   - Click **"Create role"**
   - **Trusted entity type:** AWS service
   - **Use case:** Lambda
   - Click **"Next"**

3. **Attach Policies:**
   - Search for: `alexa-habit-coach-policy` (the one you just created)
   - ✅ Check the box next to it
   - Search for: `AWSLambdaBasicExecutionRole` (AWS managed)
   - ✅ Check the box next to it
   - Click **"Next"**

4. **Name Role:**
   - **Role name:** `alexa-habit-coach-lambda-role`
   - **Description:** `Execution role for Alexa Habit Coach Lambda function`
   - Click **"Create role"**

5. **Copy Role ARN:**
   - Click on the role you just created
   - Copy the **ARN** (starts with `arn:aws:iam::`)
   - **Save this** - you'll need it when creating Lambda function

✅ **Done!** Role is ready.

---

## Step 4: Create Lambda Function (Console)

1. **Go to Lambda Console:**
   - https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions

2. **Create Function:**
   - Click **"Create function"**
   - **Function name:** `alexa-habit-coach`
   - **Runtime:** Python 3.9 or higher (3.11 recommended)
   - **Architecture:** x86_64
   - **Execution role:** Use existing role
   - **Role:** Select `alexa-habit-coach-lambda-role` (the one you created)
   - Click **"Create function"**

3. **Configure Function:**
   - **Handler:** `lambda_function.lambda_handler`
   - **Timeout:** 10 seconds
   - **Memory:** 512 MB
   - **Environment variables** (if using AI):
     - `GEMINI_API_KEY` = your-key (optional)
     - `AI_PROVIDER` = `gemini` (optional)

4. **Upload Code:**
   - You'll need to package and upload your Lambda code
   - See deployment instructions in README.md

✅ **Done!** Lambda function is ready.

---

## Step 5: Verify Everything Works

### Test S3 Access
1. Go to S3 bucket: `alexa-habit-coach-data`
2. Try uploading a test file
3. Should work without errors

### Test Lambda Role
1. Go to Lambda function
2. Check "Configuration" → "Permissions"
3. Should show: `alexa-habit-coach-lambda-role`
4. Click on role → "Permissions" tab
5. Should see both policies attached

### Test Lambda Function
1. Create a test event
2. Run test
3. Check CloudWatch logs
4. Should see successful execution

---

## Quick Checklist

- [ ] S3 bucket `alexa-habit-coach-data` created
- [ ] IAM policy `alexa-habit-coach-policy` created
- [ ] IAM role `alexa-habit-coach-lambda-role` created
- [ ] Policy attached to role
- [ ] Lambda function created with the role
- [ ] Lambda handler set to `lambda_function.lambda_handler`
- [ ] Environment variables set (if using AI)

---

## What Each Resource Does

### S3 Bucket
- Stores user habit data
- Path: `users/{user_id}.json`
- Each user has isolated data

### IAM Policy
- Grants S3 read/write access
- Grants CloudWatch logs access
- Attached to Lambda role

### IAM Role
- Lambda execution role
- Assumes permissions for Lambda function
- Trusts `lambda.amazonaws.com` service

### Lambda Function
- Runs your Alexa skill code
- Handles all user requests
- Uses the role for AWS service access

---

## Troubleshooting

### "Access Denied" in Lambda
- Check Lambda execution role is correct
- Verify policy is attached to role
- Check S3 bucket name matches

### "NoSuchBucket" Error
- Verify bucket exists in correct region
- Check bucket name: `alexa-habit-coach-data`
- Ensure region is `us-east-2`

### Lambda Can't Write to S3
- Check IAM policy includes `s3:PutObject`
- Verify policy is attached to role
- Check bucket name in code matches

---

## Next Steps

After setup:
1. Deploy your Lambda code
2. Configure Alexa skill endpoint
3. Test in Developer Console
4. Test on real device

**You're all set!** 🎉

