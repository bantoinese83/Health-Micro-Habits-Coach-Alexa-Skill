# Quick Setup Checklist (5 Minutes)

As AWS account owner with console access, follow these steps:

## ✅ Step 1: S3 Bucket (1 minute)

**URL:** https://s3.console.aws.amazon.com/s3/buckets?region=us-east-2

1. Click **"Create bucket"**
2. Name: `alexa-habit-coach-data`
3. Region: `us-east-2`
4. Click **"Create bucket"**

---

## ✅ Step 2: IAM Policy (2 minutes)

**URL:** https://console.aws.amazon.com/iam/home#/policies

1. Click **"Create policy"**
2. Click **"JSON"** tab
3. Copy/paste this JSON:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3Access",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::alexa-habit-coach-data/*"
    },
    {
      "Sid": "S3ListBucket",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::alexa-habit-coach-data"
    },
    {
      "Sid": "CloudWatchLogs",
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents"
      ],
      "Resource": "arn:aws:logs:*:*:*"
    }
  ]
}
```

4. Click **"Next"**
5. Name: `alexa-habit-coach-policy`
6. Click **"Create policy"**

---

## ✅ Step 3: IAM Role (2 minutes)

**URL:** https://console.aws.amazon.com/iam/home#/roles

1. Click **"Create role"**
2. Select **"AWS service"** → **"Lambda"**
3. Click **"Next"**
4. Search and select:
   - ✅ `alexa-habit-coach-policy`
   - ✅ `AWSLambdaBasicExecutionRole`
5. Click **"Next"**
6. Name: `alexa-habit-coach-lambda-role`
7. Click **"Create role"**
8. **Copy the Role ARN** (you'll need it!)

---

## ✅ Step 4: Lambda Function

**URL:** https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions

1. Click **"Create function"**
2. Name: `alexa-habit-coach`
3. Runtime: **Python 3.11**
4. Role: Select `alexa-habit-coach-lambda-role`
5. Click **"Create function"**
6. Set **Handler:** `lambda_function.lambda_handler`
7. Set **Timeout:** 10 seconds
8. Set **Memory:** 512 MB

---

## ✅ Done!

Your AWS resources are ready. Now:
1. Upload your Lambda code
2. Configure Alexa skill endpoint
3. Test!

**All permissions are set up correctly!** 🎉

