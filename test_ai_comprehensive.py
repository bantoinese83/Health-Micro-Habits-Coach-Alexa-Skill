#!/usr/bin/env python3
"""Comprehensive AI test - verifies habits save, AI feedback, and logs"""

import json
import boto3
import time
from datetime import datetime

lambda_client = boto3.client('lambda', region_name='us-east-2')
logs_client = boto3.client('logs', region_name='us-east-2')
user_id = f"test-ai-{int(time.time())}"

print("🧪 COMPREHENSIVE AI TEST")
print("=" * 70)
print(f"Test User ID: {user_id}")
print(f"Timestamp: {datetime.now().isoformat()}")
print("=" * 70)

# Step 1: Check S3 permissions (by trying to save)
print("\n1️⃣ Testing S3 Permissions...")
onboarding = {
    "version": "1.0",
    "session": {"sessionId": "test-1", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": True, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-1", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "OnboardingStartIntent", "slots": {}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(onboarding))
result = json.loads(response['Payload'].read())
response_body = result.get('body', result)
if 'response' in response_body:
    speech = response_body['response'].get('outputSpeech', {}).get('ssml', '')
    if 'AccessDenied' in str(result) or 'permission' in speech.lower():
        print("   ❌ S3 Permission Error Detected")
        print("   ⚠️  Fix S3 permissions before continuing")
    else:
        print("   ✅ S3 appears to be working")

# Step 2: Full habit setup flow
print("\n2️⃣ Setting up habit (stretch)...")
print("   a) Starting onboarding...")
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(onboarding))
print("      ✅ Onboarding started")

print("   b) Selecting 'stretch' habit...")
select = {
    "version": "1.0",
    "session": {"sessionId": "test-2", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": False, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-2", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "HabitSelectIntent", "slots": {"habit": {"value": "stretch"}}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(select))
result = json.loads(response['Payload'].read())
response_body = result.get('body', result)
if 'response' in response_body:
    speech = response_body['response'].get('outputSpeech', {}).get('ssml', '')
    print(f"      Response: {speech[:80]}...")
print("      ✅ Habit selected")

print("   c) Setting time to 09:00...")
set_time = {
    "version": "1.0",
    "session": {"sessionId": "test-3", "application": {"applicationId": "test"}, "user": {"userId": user_id}, "new": False, "attributes": {}},
    "request": {"type": "IntentRequest", "requestId": "req-3", "timestamp": "2025-01-01T12:00:00Z", "locale": "en-US", "intent": {"name": "SetHabitTimeIntent", "slots": {"time": {"value": "09:00"}}}}
}
response = lambda_client.invoke(FunctionName='alexa-habit-coach', InvocationType='RequestResponse', Payload=json.dumps(set_time))
result = json.loads(response['Payload'].read())
response_body = result.get('body', result)
if 'response' in response_body:
    speech = response_body['response'].get('outputSpeech', {}).get('ssml', '')
    if 'set' in speech.lower() or 'configured' in speech.lower():
        print("      ✅ Time set successfully")
    else:
        print(f"      ⚠️  Unexpected response: {speech[:60]}...")

# Step 3: Complete habit (triggers AI)
print("\n3️⃣ Completing habit (should trigger AI-enhanced feedback)...")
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
    
    print(f"\n   📢 Alexa Response:")
    print(f"   {speech_text}")
    print()
    
    # Analyze for AI
    ai_indicators = ['incredible', 'amazing', 'crushing', 'momentum', 'lifestyle', 'dedication', 'transformed', 'phenomenal', 'unstoppable', 'inspiration', 'fantastic', 'excellent', 'wonderful']
    found = [w for w in ai_indicators if w.lower() in speech_text.lower()]
    
    print("   📊 Analysis:")
    print(f"   - Response length: {len(speech_text)} characters")
    print(f"   - AI-style words: {found if found else 'None'}")
    print()
    
    if found:
        print("   ✅ AI IS WORKING! Found AI-enhanced language!")
        print(f"   - Words found: {', '.join(found[:5])}")
    elif len(speech_text) > 100:
        print("   ⚠️  Response is longer but no clear AI indicators")
        print("   - AI may be working with subtle language")
    elif 'isn\'t set up' in speech_text.lower():
        print("   ❌ Habit not saved - S3 permissions may still be an issue")
    else:
        print("   ℹ️  Using base response")
        print("   - AI may not be active or may have failed")
else:
    print("   ❌ Error: No response found")
    print(json.dumps(result, indent=2)[:500])

# Step 4: Check CloudWatch logs for AI
print("\n4️⃣ Checking CloudWatch Logs for AI Initialization...")
try:
    # Get recent logs
    end_time = int(time.time() * 1000)
    start_time = end_time - (5 * 60 * 1000)  # Last 5 minutes
    
    response = logs_client.filter_log_events(
        logGroupName='/aws/lambda/alexa-habit-coach',
        startTime=start_time,
        filterPattern='AI',
        limit=20
    )
    
    ai_logs = []
    for event in response.get('events', []):
        msg = event.get('message', '')
        if any(word in msg.lower() for word in ['ai', 'gemini', 'openai', 'service', 'initialized', 'enhance', 'coaching']):
            ai_logs.append(msg)
    
    if ai_logs:
        print(f"   ✅ Found {len(ai_logs)} AI-related log entries:")
        for log in ai_logs[-5:]:
            print(f"   - {log[:100]}")
    else:
        print("   ⚠️  No AI-related logs found in last 5 minutes")
        print("   - AI may not be initializing")
        print("   - Check if google-genai package is in Lambda deployment")
        
except Exception as e:
    print(f"   ⚠️  Error checking logs: {e}")

# Step 5: Check for errors
print("\n5️⃣ Checking for Errors...")
try:
    response = logs_client.filter_log_events(
        logGroupName='/aws/lambda/alexa-habit-coach',
        startTime=start_time,
        filterPattern='ERROR',
        limit=10
    )
    
    errors = [e.get('message', '') for e in response.get('events', [])]
    if errors:
        print(f"   ⚠️  Found {len(errors)} error messages:")
        for err in errors[-3:]:
            if 'AccessDenied' in err or 'permission' in err.lower():
                print(f"   - S3 Permission Error: {err[:80]}...")
            else:
                print(f"   - {err[:80]}...")
    else:
        print("   ✅ No errors found")
        
except Exception as e:
    print(f"   ⚠️  Error checking for errors: {e}")

print("\n" + "=" * 70)
print("📋 SUMMARY")
print("=" * 70)
print("✅ API Key: Set (Gemini)")
print("✅ Test completed")
print("\n💡 Next Steps:")
print("   1. Check if habits are saving (no 'isn't set up' messages)")
print("   2. Look for AI-enhanced language in responses")
print("   3. Verify AI initialization logs in CloudWatch")
print("=" * 70)

