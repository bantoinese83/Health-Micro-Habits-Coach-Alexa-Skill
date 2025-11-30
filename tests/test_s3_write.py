"""Test S3 write access"""
import json
from lambda_function import HabitCoachStorage, UserData

# Test S3 write
storage = HabitCoachStorage()
test_user_id = "test-user-123"

print("🧪 Testing S3 Write Access")
print("=" * 60)

# Create test user data
user_data = UserData()
user_data.habits["stretch"].enabled = True
user_data.habits["stretch"].time = "14:00"
user_data.habits["stretch"].streak = 5
user_data.onboarding_complete = True

print(f"Attempting to save data for user: {test_user_id}")
print(f"Bucket: {storage.bucket_name}")

try:
    storage.save_user_data(test_user_id, user_data)
    print("✅ SAVE SUCCESSFUL - No errors!")
    print("\nNow testing read...")
    
    # Try to read it back
    loaded_data = storage.load_user_data(test_user_id)
    if loaded_data.habits["stretch"].streak == 5:
        print("✅ READ SUCCESSFUL - Data persisted correctly!")
        print(f"   Streak: {loaded_data.habits['stretch'].streak}")
        print(f"   Enabled: {loaded_data.habits['stretch'].enabled}")
        print(f"   Time: {loaded_data.habits['stretch'].time}")
    else:
        print("⚠️  Data read but values don't match")
        
except Exception as e:
    error_msg = str(e)
    if "NoSuchBucket" in error_msg:
        print("❌ Bucket does not exist")
    elif "AccessDenied" in error_msg or "403" in error_msg:
        print("❌ Access Denied - Lambda execution role needs S3 permissions")
        print("\nRequired IAM permissions for Lambda:")
        print("  - s3:GetObject on arn:aws:s3:::alexa-habit-coach-data/*")
        print("  - s3:PutObject on arn:aws:s3:::alexa-habit-coach-data/*")
    else:
        print(f"❌ Error: {e}")

print("\n" + "=" * 60)

