"""Test deployed Lambda function"""
import json
import boto3

FUNCTION_NAME = "alexa-habit-coach"
REGION = "us-east-2"

# Create Lambda client
lambda_client = boto3.client("lambda", region_name=REGION)

# Test event
test_event = {
    "version": "1.0",
    "session": {
        "sessionId": "test-session-123",
        "application": {"applicationId": "amzn1.ask.skill.test"},
        "user": {"userId": "test-user-123"},
        "new": True,
        "attributes": {},
    },
    "context": {
        "System": {
            "application": {"applicationId": "amzn1.ask.skill.test"},
            "user": {"userId": "test-user-123"},
            "device": {"deviceId": "test-device"},
        }
    },
    "request": {
        "type": "LaunchRequest",
        "requestId": "test-request-123",
        "timestamp": "2025-01-01T00:00:00Z",
        "locale": "en-US",
    },
}

print("🧪 Testing Deployed Lambda Function")
print("=" * 60)
print()

try:
    print(f"Invoking function: {FUNCTION_NAME}")
    print(f"Region: {REGION}")
    print()

    response = lambda_client.invoke(
        FunctionName=FUNCTION_NAME,
        InvocationType="RequestResponse",
        Payload=json.dumps(test_event),
    )

    # Read response
    response_payload = json.loads(response["Payload"].read())

    print("✅ Function invoked successfully!")
    print()
    print("Response:")
    print(json.dumps(response_payload, indent=2))
    print()

    # Check for errors
    if "errorMessage" in response_payload:
        print("❌ Error in function:")
        print(response_payload["errorMessage"])
        if "stackTrace" in response_payload:
            print("\nStack trace:")
            for line in response_payload["stackTrace"]:
                print(f"  {line}")
    else:
        print("✅ Function executed successfully!")
        if "response" in response_payload:
            output_speech = (
                response_payload.get("response", {})
                .get("outputSpeech", {})
                .get("text", "No text")
            )
            print(f"\nSpoken response: {output_speech}")

except lambda_client.exceptions.ResourceNotFoundException:
    print(f"❌ Function '{FUNCTION_NAME}' not found")
    print("   Create it first via AWS Console")
    print("   See: LAMBDA_DEPLOY.md")

except Exception as e:
    print(f"❌ Error: {e}")
    print("\nMake sure:")
    print("  1. Function is created")
    print("  2. Function name is correct")
    print("  3. You have invoke permissions")

print()

