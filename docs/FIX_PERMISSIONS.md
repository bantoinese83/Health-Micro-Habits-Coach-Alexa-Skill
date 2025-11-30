# Fix IAM Permissions for Lambda Creation

## Issue
Your IAM user has **explicit deny policies** that prevent Lambda creation via CLI.

## Solution Options

### Option 1: Create Lambda via Console (Easiest - 2 minutes)

Since you have console access, this is the fastest way:

1. **Go to Lambda Console:**
   - https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions

2. **Create Function:**
   - Click "Create function"
   - Name: `alexa-habit-coach`
   - Runtime: Python 3.11
   - Role: `alexa-habit-coach-lambda-role`
   - Click "Create function"

3. **Upload Code:**
   - Upload `lambda-deployment.zip`
   - Handler: `lambda_function.lambda_handler`
   - Save

**Done!** ✅

---

### Option 2: Remove Explicit Deny Policies (For CLI Access)

If you want CLI access, you need to remove the explicit deny policies:

1. **Go to IAM Console:**
   - https://console.aws.amazon.com/iam/home#/users/bryan_antoine

2. **Check Policies:**
   - Click "Permissions" tab
   - Look for policies with "Deny" in the name
   - Note which policies have explicit denies

3. **Remove Deny Policies:**
   - Click on each policy
   - Look for statements with `"Effect": "Deny"`
   - Either:
     - Remove the deny statement, OR
     - Detach the policy from your user

4. **Add Allow Policy:**
   - Attach `lambda-developer-policy` (created in `lambda-dev-policy.json`)
   - Or attach `AWSLambda_FullAccess` temporarily

5. **Test:**
   ```bash
   ./deploy_lambda.sh
   ```

---

### Option 3: Use Root Account (Not Recommended)

As account owner, you could use root account credentials, but this is **not recommended** for security.

---

## Recommended: Use Console

Since you have console access and the deployment package is ready:

1. ✅ Deployment package: `lambda-deployment.zip` (28 MB)
2. ✅ Role exists: `alexa-habit-coach-lambda-role`
3. ✅ All code packaged
4. ⏭️ Just upload via console

**Time: 2 minutes vs 10+ minutes to fix IAM policies**

---

## After Lambda is Created

Once the function exists (via console or CLI), you can:

1. **Test it:**
   ```bash
   python test_lambda_deployed.py
   ```

2. **Update code:**
   ```bash
   ./deploy_lambda.sh  # Will update existing function
   ```

3. **Configure Alexa skill** to use the function ARN

---

## Quick Console Steps

1. **Lambda Console:** https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions
2. **Create function** → Use existing role → `alexa-habit-coach-lambda-role`
3. **Upload** → `lambda-deployment.zip`
4. **Handler:** `lambda_function.lambda_handler`
5. **Test!**

**That's it!** 🚀

