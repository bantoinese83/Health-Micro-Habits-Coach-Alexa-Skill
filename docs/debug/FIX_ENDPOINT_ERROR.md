# Fix "Invalid Trigger Setting" Error

## Error
```
The trigger setting for the Lambda arn:aws:lambda:us-east-2:207567764406:function:alexa-habit-coach is invalid.
Error code: SkillManifestError
```

## Cause
Lambda function doesn't have permission for Alexa to invoke it.

## Solution

### Option 1: Add Permission via AWS Console (Easiest)

1. **Go to Lambda Console:**
   - https://console.aws.amazon.com/lambda/home?region=us-east-2#/functions/alexa-habit-coach

2. **Add Alexa Trigger:**
   - Click **"Configuration"** tab
   - Click **"Triggers"** in left sidebar
   - Click **"+ Add trigger"**
   - Select **"Alexa Skills Kit"**
   - **Skill ID:** `amzn1.ask.skill.26472976-a90d-4670-9454-1041907540fc`
   - Click **"Add"**

3. **Verify:**
   - Should see Alexa Skills Kit in triggers list
   - Permission is automatically added

4. **Go back to Developer Console:**
   - Try saving endpoint again
   - Should work now!

### Option 2: Add Permission via CLI

Run:
```bash
./add_alexa_permission.sh
```

Or manually:
```bash
aws lambda add-permission \
    --function-name alexa-habit-coach \
    --statement-id alexa-skill-access \
    --action lambda:InvokeFunction \
    --principal alexa-appkit.amazon.com \
    --region us-east-2
```

### Option 3: Use AWS Console Lambda Permissions

1. **Lambda Console** → Your function
2. **Configuration** → **Permissions**
3. **Resource-based policy** → **Add permissions**
4. **Principal:** `alexa-appkit.amazon.com`
5. **Action:** `lambda:InvokeFunction`
6. **Statement ID:** `alexa-skill-access`
7. Click **"Save"**

## Verification

After adding permission:

1. **Check Lambda Policy:**
   ```bash
   aws lambda get-policy --function-name alexa-habit-coach --region us-east-2
   ```

2. **Should see:**
   - Principal: `alexa-appkit.amazon.com`
   - Action: `lambda:InvokeFunction`

3. **Try saving endpoint again:**
   - Go back to Developer Console
   - Save endpoint
   - Should work!

## Common Issues

### "Permission already exists"
- That's OK! Try saving endpoint again
- The permission might have been added

### "Access Denied"
- Your IAM user needs `lambda:AddPermission`
- Use AWS Console instead (Option 1)

### Still doesn't work
- Verify Function ARN is correct
- Check region matches (us-east-2)
- Ensure skill ID is correct

## Quick Fix

**Fastest method:** Use AWS Console → Add Alexa Skills Kit trigger

This automatically adds the permission and configures everything!

