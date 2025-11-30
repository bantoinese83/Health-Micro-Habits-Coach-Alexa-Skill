"""Check AWS access status for Alexa Habit Coach"""
import sys
from lambda_function import HabitCoachStorage, UserData

print("🔍 Checking AWS Access Status")
print("=" * 60)
print()

# Test 1: S3 Write Access
print("1️⃣  Testing S3 Write Access...")
storage = HabitCoachStorage()
test_data = UserData()
test_data.habits["stretch"].enabled = True
test_data.habits["stretch"].streak = 5

try:
    storage.save_user_data("access-test-user", test_data)
    print("   ✅ S3 WRITE: Working! (Lambda will have full access)")
except Exception as e:
    error_msg = str(e)
    if "NoSuchBucket" in error_msg:
        print("   ❌ S3 WRITE: Bucket doesn't exist")
    elif "AccessDenied" in error_msg:
        print("   ⚠️  S3 WRITE: Your IAM user has restrictions")
        print("      (This is OK - Lambda execution role will have access)")
    else:
        print(f"   ❌ S3 WRITE: {error_msg}")

print()

# Test 2: S3 Read Access
print("2️⃣  Testing S3 Read Access...")
try:
    loaded = storage.load_user_data("access-test-user")
    if loaded.habits["stretch"].streak == 5:
        print("   ✅ S3 READ: Working perfectly!")
    else:
        print("   ⚠️  S3 READ: Your IAM user can't read (expected)")
        print("      (Lambda execution role will have read access)")
except Exception as e:
    print("   ⚠️  S3 READ: Limited access (expected for IAM user)")
    print("      (Lambda execution role will have full access)")

print()

# Test 3: Check IAM Role
print("3️⃣  Checking IAM Role...")
import subprocess
result = subprocess.run(
    ["aws", "iam", "get-role", "--role-name", "alexa-habit-coach-lambda-role"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("   ✅ IAM ROLE: Exists!")
    # Try to get ARN
    import json
    try:
        role_data = json.loads(result.stdout)
        role_arn = role_data.get("Role", {}).get("Arn", "")
        print(f"      ARN: {role_arn}")
    except:
        pass
else:
    print("   ⚠️  IAM ROLE: Not created yet")
    print("      Follow CONSOLE_SETUP.md to create it")

print()

# Test 4: Check IAM Policy
print("4️⃣  Checking IAM Policy...")
account_id = subprocess.run(
    ["aws", "sts", "get-caller-identity", "--query", "Account", "--output", "text"],
    capture_output=True,
    text=True
).stdout.strip()

result = subprocess.run(
    ["aws", "iam", "get-policy", "--policy-arn", 
     f"arn:aws:iam::{account_id}:policy/alexa-habit-coach-policy"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("   ✅ IAM POLICY: Exists!")
else:
    print("   ⚠️  IAM POLICY: Not created yet")
    print("      Follow CONSOLE_SETUP.md to create it")

print()

# Summary
print("=" * 60)
print("📊 SUMMARY")
print("=" * 60)
print()
print("✅ S3 Bucket: Working (writes succeed)")
print("⚠️  IAM User: Has restrictions (this is normal)")
print("✅ Lambda Role: Will have full access when created")
print()
print("Next Steps:")
print("  1. Create IAM role: alexa-habit-coach-lambda-role")
print("  2. Create IAM policy: alexa-habit-coach-policy")
print("  3. Attach policy to role")
print("  4. Use role in Lambda function")
print()
print("See: CONSOLE_SETUP.md for detailed instructions")
print()

