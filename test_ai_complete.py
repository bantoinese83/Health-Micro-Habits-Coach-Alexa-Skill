#!/usr/bin/env python3
"""Test AI integration by completing a habit and checking for AI-enhanced feedback"""

import json
import boto3
import time

lambda_client = boto3.client('lambda', region_name='us-east-2')
user_id = f"test-ai-{int(time.time())}"

print("🧪 Testing AI Integration")
print("=" * 70)

# Step 1: Start onboarding
print("\n1️⃣ Starting onboarding...")
onboarding = {
    "version": "1.0",
    "session": {"sessionId": "test-1", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": True, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-1", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "OnboardingStartIntent", "slots": {}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(onboarding))
print("   ✅ Onboarding started")

# Step 2: Select stretch habit
print("\n2️⃣ Selecting 'stretch' habit...")
select = {
    "version": "1.0",
    "session": {"sessionId": "test-2", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": False, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-2", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "HabitSelectIntent", "slots": {"habit": {"value": "stretch"}}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(select))
result = json.loads(response['Payload'].read())
print("   ✅ Habit selected")

# Step 3: Set time
print("\n3️⃣ Setting time to 09:00...")
set_time = {
    "version": "1.0",
    "session": {"sessionId": "test-3", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": False, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-3", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "SetHabitTimeIntent", "slots": {"time": {"value": "09:00"}}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(set_time))
print("   ✅ Time set")

# Step 4: Complete habit (THIS SHOULD TRIGGER AI!)
print("\n4️⃣ Completing habit (should trigger AI-enhanced feedback)...")
complete = {
    "version": "1.0",
    "session": {"sessionId": "test-4", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": False, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-4", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "CompleteHabitIntent", "slots": {"habit": {"value": "stretch"}}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(complete))
result = json.loads(response['Payload'].read())
response_body = result.get('body', result)

if 'response' in response_body:
    output_speech = response_body['response'].get('outputSpeech', {})
    speech_text = output_speech.get('ssml', output_speech.get('text', ''))
    speech_text = speech_text.replace('<speak>', '').replace('</speak>', '').strip()
    
    print(f"\n📢 Alexa Response:")
    print(f"   {speech_text}")
    print()
    
    # Analyze response
    ai_indicators = ['incredible', 'amazing', 'crushing', 'momentum', 'lifestyle', 'dedication', 'transformed', 'phenomenal', 'unstoppable', 'inspiration']
    found = [w for w in ai_indicators if w.lower() in speech_text.lower()]
    
    print("=" * 70)
    print("📊 Analysis:")
    print(f"   Response length: {len(speech_text)} characters")
    print(f"   AI-style words found: {found if found else 'None'}")
    print()
    
    if found:
        print("✅ AI IS WORKING! Found AI-enhanced language!")
        print(f"   Words: {', '.join(found)}")
    elif len(speech_text) > 100:
        print("⚠️  Response is longer but no clear AI indicators")
        print("   AI may be working but using subtle language")
    else:
        print("ℹ️  Using base response (AI may not be active or failed)")
        print("   Check CloudWatch logs for AI initialization messages")
    
    print("=" * 70)
else:
    print("❌ Error: No response found")
    print(json.dumps(result, indent=2))

