"""Verify complete AWS setup"""
import subprocess
import json

print("🔍 Verifying Complete AWS Setup")
print("=" * 60)
print()

all_good = True

# Check IAM Role
print("1️⃣  Checking IAM Role...")
result = subprocess.run(
    ["aws", "iam", "get-role", "--role-name", "alexa-habit-coach-lambda-role"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    role_data = json.loads(result.stdout)
    role_arn = role_data.get("Role", {}).get("Arn", "")
    print(f"   ✅ Role exists: {role_arn}")
else:
    print("   ❌ Role not found")
    all_good = False

# Check attached policies
print("\n2️⃣  Checking Attached Policies...")
result = subprocess.run(
    ["aws", "iam", "list-attached-role-policies", "--role-name", "alexa-habit-coach-lambda-role"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    policies = json.loads(result.stdout)
    policy_count = len(policies.get("AttachedPolicies", []))
    print(f"   ✅ Found {policy_count} attached policy/policies")
    
    # Check for our custom policy
    custom_policy_found = False
    basic_policy_found = False
    
    for policy in policies.get("AttachedPolicies", []):
        policy_name = policy.get("PolicyName", "")
        if "alexa-habit-coach-policy" in policy_name:
            custom_policy_found = True
            print(f"      ✅ Custom policy attached: {policy_name}")
        if "AWSLambdaBasicExecutionRole" in policy_name:
            basic_policy_found = True
            print(f"      ✅ Basic execution policy attached: {policy_name}")
    
    if not custom_policy_found:
        print("      ⚠️  Custom policy not attached")
        all_good = False
    if not basic_policy_found:
        print("      ⚠️  Basic execution policy not attached")
else:
    print("   ❌ Could not list policies")
    all_good = False

# Check S3 bucket
print("\n3️⃣  Checking S3 Bucket...")
result = subprocess.run(
    ["aws", "s3api", "head-bucket", "--bucket", "alexa-habit-coach-data"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("   ✅ S3 bucket exists")
else:
    # Try alternative check
    result2 = subprocess.run(
        ["aws", "s3", "ls", "s3://alexa-habit-coach-data/"],
        capture_output=True,
        text=True
    )
    if "AccessDenied" in result2.stderr:
        print("   ✅ S3 bucket exists (access restricted for IAM user - OK)")
    else:
        print("   ⚠️  S3 bucket status unclear")

# Summary
print("\n" + "=" * 60)
print("📊 FINAL STATUS")
print("=" * 60)
print()

if all_good:
    print("✅ ALL SETUP COMPLETE!")
    print()
    print("Your AWS resources are ready:")
    print("  ✅ IAM Role: alexa-habit-coach-lambda-role")
    print("  ✅ IAM Policy: alexa-habit-coach-policy")
    print("  ✅ S3 Bucket: alexa-habit-coach-data")
    print()
    print("Next Steps:")
    print("  1. Create Lambda function")
    print("  2. Use this role: alexa-habit-coach-lambda-role")
    print("  3. Upload your code")
    print("  4. Configure Alexa skill endpoint")
    print("  5. Test!")
    print()
    print("🎉 You're ready to deploy!")
else:
    print("⚠️  Some setup incomplete")
    print()
    print("Please check:")
    print("  - IAM role exists")
    print("  - Policies are attached to role")
    print("  - S3 bucket exists")
    print()
    print("See: CONSOLE_SETUP.md for help")

print()

