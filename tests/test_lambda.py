"""Quick test script for Lambda function locally"""
import json
from datetime import datetime, timezone

from lambda_function import lambda_handler


def create_test_event(
    request_type: str = "LaunchRequest",
    intent_name: str | None = None,
    slots: dict[str, str] | None = None,
    user_id: str = "test-user-123",
) -> dict:
    """Create a test Alexa event"""
    event = {
        "version": "1.0",
        "session": {
            "sessionId": f"test-session-{datetime.now().timestamp()}",
            "application": {"applicationId": "amzn1.ask.skill.test"},
            "user": {"userId": user_id},
            "new": True,
            "attributes": {},
        },
        "context": {
            "System": {
                "application": {"applicationId": "amzn1.ask.skill.test"},
                "user": {"userId": user_id},
                "device": {
                    "deviceId": "test-device",
                    "supportedInterfaces": {},
                },
            }
        },
        "request": {
            "type": request_type,
            "requestId": f"test-request-{datetime.now().timestamp()}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "locale": "en-US",
        },
    }

    if request_type == "IntentRequest" and intent_name:
        intent_data: dict = {
            "name": intent_name,
            "confirmationStatus": "NONE",
        }
        if slots:
            intent_data["slots"] = {
                slot_name: {
                    "name": slot_name,
                    "value": slot_value,
                    "confirmationStatus": "NONE",
                }
                for slot_name, slot_value in slots.items()
            }
        event["request"]["intent"] = intent_data

    return event


def test_launch():
    """Test LaunchRequest"""
    print("=" * 60)
    print("TEST: LaunchRequest")
    print("=" * 60)
    event = create_test_event("LaunchRequest")
    response = lambda_handler(event, None)
    print("Response:")
    print(json.dumps(response, indent=2))
    if "outputSpeech" in response.get("response", {}):
        text = response["response"]["outputSpeech"].get("text", "")
        print(f"\nSpoken: {text}")
    print()


def test_check_streaks():
    """Test CheckStreaksIntent"""
    print("=" * 60)
    print("TEST: CheckStreaksIntent")
    print("=" * 60)
    event = create_test_event(
        "IntentRequest", intent_name="CheckStreaksIntent"
    )
    response = lambda_handler(event, None)
    print("Response:")
    print(json.dumps(response, indent=2))
    if "outputSpeech" in response.get("response", {}):
        text = response["response"]["outputSpeech"].get("text", "")
        print(f"\nSpoken: {text}")
    print()


def test_complete_habit():
    """Test CompleteHabitIntent"""
    print("=" * 60)
    print("TEST: CompleteHabitIntent (stretch)")
    print("=" * 60)
    event = create_test_event(
        "IntentRequest",
        intent_name="CompleteHabitIntent",
        slots={"habit": "stretch"},
    )
    response = lambda_handler(event, None)
    print("Response:")
    print(json.dumps(response, indent=2))
    if "outputSpeech" in response.get("response", {}):
        text = response["response"]["outputSpeech"].get("text", "")
        print(f"\nSpoken: {text}")
    print()


def test_onboarding():
    """Test onboarding flow"""
    print("=" * 60)
    print("TEST: OnboardingStartIntent")
    print("=" * 60)
    event = create_test_event(
        "IntentRequest", intent_name="OnboardingStartIntent"
    )
    response = lambda_handler(event, None)
    print("Response:")
    print(json.dumps(response, indent=2))
    if "outputSpeech" in response.get("response", {}):
        text = response["response"]["outputSpeech"].get("text", "")
        print(f"\nSpoken: {text}")
    print()


def test_help():
    """Test HelpIntent"""
    print("=" * 60)
    print("TEST: HelpIntent")
    print("=" * 60)
    event = create_test_event("IntentRequest", intent_name="AMAZON.HelpIntent")
    response = lambda_handler(event, None)
    print("Response:")
    print(json.dumps(response, indent=2))
    if "outputSpeech" in response.get("response", {}):
        text = response["response"]["outputSpeech"].get("text", "")
        print(f"\nSpoken: {text}")
    print()


if __name__ == "__main__":
    print("\n🧪 Testing Alexa Habit Coach Lambda Function\n")

    try:
        test_launch()
        test_help()
        test_onboarding()
        test_check_streaks()
        test_complete_habit()

        print("=" * 60)
        print("✅ All tests completed!")
        print("=" * 60)
        print("\nNote: S3 operations will fail without AWS credentials.")
        print("For full testing, use AWS credentials or mock S3.")

    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback

        traceback.print_exc()

