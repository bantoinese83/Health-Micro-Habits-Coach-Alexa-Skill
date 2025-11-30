# Complete AWS Setup Guide

As the AWS account owner, follow these steps to set up full access for your Alexa Habit Coach skill.

## Quick Setup (Automated)

Run the setup script:

```bash
chmod +x setup_aws_full.sh
./setup_aws_full.sh
```

This will automatically:
- ✅ Verify/create S3 bucket
- ✅ Create IAM policy with all required permissions
- ✅ Create Lambda execution role
- ✅ Attach all necessary policies

## Manual Setup (Step-by-Step)

### Step 1: S3 Bucket

1. **Go to S3 Console:**
   - https://s3.console.aws.amazon.com/s3/buckets?region=us-east-2

2. **Create Bucket (if not exists):**
   - Click "Create bucket"
   - Name: `alexa-habit-coach-data`
   - Region: `us-east-2`
   - Click "Create bucket"

### Step 2: IAM Policy

1. **Go to IAM Console:**
   - https://console.aws.amazon.com/iam/home#/policies

2. **Create Policy:**
   - Click "Create policy"
   - Click "JSON" tab
   - Paste the contents of `iam-policy.json`
   - Click "Next"
   - Name: `alexa-habit-coach-policy`
   - Description: "Full access for Alexa Habit Coach skill"
   - Click "Create policy"

### Step 3: Lambda Execution Role

1. **Go to IAM Roles:**
   - https://console.aws.amazon.com/iam/home#/roles

2. **Create Role:**
   - Click "Create role"
   - Trusted entity: **AWS service**
   - Use case: **Lambda**
   - Click "Next"

3. **Attach Policies:**
   - Search and select: `alexa-habit-coach-policy` (the one you just created)
   - Search and select: `AWSLambdaBasicExecutionRole` (AWS managed)
   - Click "Next"

4. **Name Role:**
   - Role name: `alexa-habit-coach-lambda-role`
   - Description: "Execution role for Alexa Habit Coach Lambda function"
   - Click "Create role"

5. **Note the Role ARN:**
   - Copy the ARN (you'll need it when creating Lambda function)
   - Format: `arn:aws:iam::YOUR_ACCOUNT_ID:role/alexa-habit-coach-lambda-role`

## Required Permissions Summary

### S3 Permissions
- ✅ `s3:GetObject` - Read user data
- ✅ `s3:PutObject` - Save user data
- ✅ `s3:DeleteObject` - Delete user data (optional)
- ✅ `s3:ListBucket` - List objects (optional, for debugging)

### CloudWatch Logs
- ✅ `logs:CreateLogGroup` - Create log groups
- ✅ `logs:CreateLogStream` - Create log streams
- ✅ `logs:PutLogEvents` - Write logs

### Lambda Basic Execution
- ✅ `AWSLambdaBasicExecutionRole` - Basic Lambda execution

## Verify Setup

### Check S3 Bucket
```bash
aws s3 ls s3://alexa-habit-coach-data/
```

### Check IAM Role
```bash
aws iam get-role --role-name alexa-habit-coach-lambda-role
```

### Check IAM Policy
```bash
aws iam get-policy --policy-arn arn:aws:iam::YOUR_ACCOUNT_ID:policy/alexa-habit-coach-policy
```

## Lambda Function Configuration

When creating/updating your Lambda function:

1. **Runtime:** Python 3.9 or higher
2. **Handler:** `lambda_function.lambda_handler`
3. **Role:** Use the ARN from Step 3 above
4. **Timeout:** 10 seconds (recommended)
5. **Memory:** 512 MB (recommended for AI features)

### Environment Variables (Optional)

If using AI features:
- `GEMINI_API_KEY` - Your Gemini API key
- `OPENAI_API_KEY` - Your OpenAI API key
- `AI_PROVIDER` - `gemini` or `openai`

## Testing Permissions

After setup, test with:

```bash
# Test S3 access
aws s3 ls s3://alexa-habit-coach-data/

# Test Lambda role (if Lambda exists)
aws lambda get-function --function-name alexa-habit-coach
```

## Troubleshooting

### "Access Denied" Errors

1. **Check IAM Role:**
   - Ensure role is attached to Lambda function
   - Verify role has correct policies

2. **Check S3 Bucket:**
   - Ensure bucket exists
   - Verify bucket name matches: `alexa-habit-coach-data`

3. **Check Policy:**
   - Verify policy is attached to role
   - Check policy JSON is correct

### "NoSuchBucket" Errors

- Create bucket using Step 1 above
- Verify bucket name matches exactly

### Lambda Can't Assume Role

- Check trust policy allows `lambda.amazonaws.com`
- Verify role ARN is correct in Lambda configuration

## Security Best Practices

1. **Least Privilege:**
   - Only grant permissions needed
   - Don't use `*` in Resource ARNs unless necessary

2. **Separate Roles:**
   - Use different roles for dev/prod
   - Don't share roles between projects

3. **Monitor Access:**
   - Enable CloudTrail
   - Review IAM access logs

4. **Rotate Credentials:**
   - Regularly rotate API keys
   - Use AWS Secrets Manager for sensitive data

## Next Steps

After setup:

1. ✅ Deploy Lambda function with the role
2. ✅ Configure Alexa skill endpoint
3. ✅ Test in Developer Console
4. ✅ Test on real device
5. ✅ Monitor CloudWatch logs

## Quick Reference

- **S3 Bucket:** `alexa-habit-coach-data`
- **Region:** `us-east-2`
- **IAM Role:** `alexa-habit-coach-lambda-role`
- **IAM Policy:** `alexa-habit-coach-policy`
- **Lambda Handler:** `lambda_function.lambda_handler`

