# S3 Bucket Setup Guide

## Current Status

Your AWS credentials are configured, but the S3 bucket `alexa-habit-coach-data` doesn't exist yet.

## Quick Setup

### Option 1: AWS Console (Easiest)

1. **Go to S3 Console:**
   - https://s3.console.aws.amazon.com/s3/buckets?region=us-east-2

2. **Create Bucket:**
   - Click **"Create bucket"**
   - **Bucket name:** `alexa-habit-coach-data`
   - **Region:** `us-east-2` (Ohio)
   - Click **"Create bucket"**

3. **Done!** ✅

### Option 2: AWS CLI (If you have permissions)

```bash
aws s3 mb s3://alexa-habit-coach-data --region us-east-2
```

### Option 3: Use Setup Script

```bash
./setup_s3.sh
```

## Permissions Required

Your **Lambda execution role** needs these permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::alexa-habit-coach-data/*"
    }
  ]
}
```

## Testing Without S3

For local testing, the code will:
- ✅ Work without S3 (returns default data)
- ✅ Log warnings about missing bucket
- ✅ Function correctly for testing

The S3 errors you see are **expected** during local testing without the bucket.

## Verify Setup

After creating the bucket, verify it works:

```bash
# Check bucket exists
aws s3api head-bucket --bucket alexa-habit-coach-data

# Test write (if you have permissions)
echo '{"test": "data"}' | aws s3 cp - s3://alexa-habit-coach-data/test.json
```

## For Lambda Deployment

When deploying to Lambda:
1. Create the bucket (if not done)
2. Ensure Lambda execution role has S3 permissions
3. The skill will automatically use the bucket

## Current Configuration

- **Bucket Name:** `alexa-habit-coach-data`
- **Region:** `us-east-2`
- **Path:** `users/{user_id}.json`

## Troubleshooting

### "AccessDenied" Error
- Your IAM user doesn't have bucket creation permissions
- Ask your AWS administrator to create the bucket
- Or use AWS Console (if you have access)

### "NoSuchBucket" Error
- Bucket doesn't exist yet
- Create it using one of the methods above
- For local testing, this is OK - code will use default data

### Lambda Can't Access S3
- Check Lambda execution role has S3 permissions
- Verify bucket name matches: `alexa-habit-coach-data`
- Check bucket region matches Lambda region

