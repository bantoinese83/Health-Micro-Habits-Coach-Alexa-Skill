# Testing Your Alexa Habit Coach Skill

## Quick Start Testing

### 1. **Alexa Developer Console Simulator** (Easiest)
- No device needed
- Test all intents and responses
- See JSON requests/responses

### 2. **Test on Real Alexa Device**
- Most realistic experience
- Test voice interactions
- Verify audio quality

### 3. **Local Lambda Testing**
- Test Lambda function directly
- Debug without deploying
- Fast iteration

---

## Method 1: Alexa Developer Console Simulator

### Setup
1. Go to [Alexa Developer Console](https://developer.amazon.com/alexa/console/ask)
2. Open your skill
3. Click **"Test"** tab
4. Enable **"Test"** mode (toggle in top right)

### Testing Intents

**Launch the skill:**
```
"open health micro habits coach"
"launch health micro habits coach"
```

**Test Onboarding:**
```
"start setup"
"begin setup"
"set up habits"
```

**Test Habit Selection:**
```
"stretch"
"water"
"eye breaks"
```

**Test Time Setting:**
```
"2 PM"
"9 in the morning"
"afternoon"
"evening"
```

**Test Completion:**
```
"I did my stretch"
"I completed water"
"stretch done"
```

**Test Progress:**
```
"check my streaks"
"how am I doing"
"show my progress"
```

### Viewing Responses
- See JSON request/response in console
- Listen to audio response
- Check session attributes
- View logs

---

## Method 2: Test on Real Alexa Device

### Prerequisites
1. Skill must be in **Development** mode
2. Device must use same Amazon account as Developer Console
3. Skill must be enabled for testing

### Steps
1. **Enable Skill for Testing:**
   - Developer Console → Test tab
   - Enable "Test" mode
   - Note your invocation name: "health micro habits coach"

2. **Test on Device:**
   ```
   "Alexa, open health micro habits coach"
   "Alexa, tell health micro habits coach to start setup"
   "Alexa, ask health micro habits coach to check my streaks"
   ```

3. **Verify:**
   - Responses are clear and natural
   - Intents are recognized correctly
   - Session flow works smoothly

---

## Method 3: Local Lambda Testing

### Create Test Script

Create `test_lambda.py`:

```python
"""Test Lambda function locally"""
import json
from lambda_function import lambda_handler

# Sample LaunchRequest
launch_request = {
    "version": "1.0",
    "session": {
        "sessionId": "test-session",
        "application": {"applicationId": "test-app"},
        "user": {"userId": "test-user-123"},
        "new": True,
    },
    "context": {
        "System": {
            "application": {"applicationId": "test-app"},
            "user": {"userId": "test-user-123"},
        }
    },
    "request": {
        "type": "LaunchRequest",
        "requestId": "test-request",
        "timestamp": "2025-01-01T00:00:00Z",
        "locale": "en-US",
    },
}

# Test Launch
print("Testing LaunchRequest...")
response = lambda_handler(launch_request, None)
print("Response:", json.dumps(response, indent=2))
print("\n" + "="*50 + "\n")

# Test Intent
intent_request = {
    "version": "1.0",
    "session": {
        "sessionId": "test-session",
        "application": {"applicationId": "test-app"},
        "user": {"userId": "test-user-123"},
        "new": False,
    },
    "context": {
        "System": {
            "application": {"applicationId": "test-app"},
            "user": {"userId": "test-user-123"},
        }
    },
    "request": {
        "type": "IntentRequest",
        "requestId": "test-request-2",
        "timestamp": "2025-01-01T00:00:00Z",
        "locale": "en-US",
        "intent": {
            "name": "CheckStreaksIntent",
            "confirmationStatus": "NONE",
        },
    },
}

print("Testing CheckStreaksIntent...")
response = lambda_handler(intent_request, None)
print("Response:", json.dumps(response, indent=2))
```

### Run Tests
```bash
# Activate venv
source venv/bin/activate

# Run test
python test_lambda.py
```

---

## Method 4: Unit Testing

### Install Testing Dependencies
```bash
pip install pytest pytest-mock
```

### Create `tests/test_handlers.py`

```python
"""Unit tests for Alexa skill handlers"""
import pytest
from unittest.mock import Mock, patch
from lambda_function import (
    get_streak_feedback,
    parse_time,
    normalize_habit_name,
    get_time_based_suggestion,
)

def test_get_streak_feedback():
    """Test streak feedback generation"""
    assert "starting" in get_streak_feedback(0).lower()
    assert "day one" in get_streak_feedback(1).lower()
    assert "5 days" in get_streak_feedback(5)

def test_parse_time():
    """Test time parsing"""
    assert parse_time("2 PM") == "14:00"
    assert parse_time("9 AM") == "09:00"
    assert parse_time("morning") == "09:00"
    assert parse_time("afternoon") == "14:00"

def test_normalize_habit_name():
    """Test habit name normalization"""
    assert normalize_habit_name("stretch") == "stretch"
    assert normalize_habit_name("STRETCH") == "stretch"
    assert normalize_habit_name("invalid") is None

def test_get_time_based_suggestion():
    """Test time-based suggestions"""
    suggestion = get_time_based_suggestion()
    assert suggestion in ["stretch", "water", "eyes", None]
```

### Run Tests
```bash
pytest tests/
```

---

## Method 5: Integration Testing with ASK SDK Testing

### Install ASK SDK Testing
```bash
pip install ask-sdk-test
```

### Create `tests/integration_test.py`

```python
"""Integration tests using ASK SDK testing utilities"""
from ask_sdk_testing import skill_testing
from lambda_function import lambda_handler

def test_launch_request():
    """Test skill launch"""
    test = skill_testing.SkillTestBuilder(
        skill_id="test-skill",
        skill_handler=lambda_handler,
    )
    
    test.request("LaunchRequest").should_return_card(None)
    test.request("LaunchRequest").should_return_speech_containing("Welcome")
    
    test.execute()

def test_complete_habit_intent():
    """Test habit completion"""
    test = skill_testing.SkillTestBuilder(
        skill_id="test-skill",
        skill_handler=lambda_handler,
    )
    
    test.request("CompleteHabitIntent").with_slot("habit", "stretch")
    test.request("CompleteHabitIntent").should_return_speech_containing("done")
    
    test.execute()
```

---

## Method 6: Testing with Mock S3

### Create `tests/test_with_mock_s3.py`

```python
"""Test with mocked S3 storage"""
import pytest
from unittest.mock import Mock, patch
from lambda_function import HabitCoachStorage, UserData

def test_load_user_data():
    """Test loading user data from S3"""
    mock_s3 = Mock()
    mock_s3.get_object.return_value = {
        "Body": Mock(read=lambda: b'{"habits": {}, "onboarding_complete": false}')
    }
    
    storage = HabitCoachStorage(s3_client=mock_s3)
    user_data = storage.load_user_data("test-user")
    
    assert isinstance(user_data, UserData)
    assert user_data.onboarding_complete is False

def test_save_user_data():
    """Test saving user data to S3"""
    mock_s3 = Mock()
    storage = HabitCoachStorage(s3_client=mock_s3)
    user_data = UserData()
    
    storage.save_user_data("test-user", user_data)
    
    mock_s3.put_object.assert_called_once()
```

---

## Testing Checklist

### Basic Functionality
- [ ] Skill launches correctly
- [ ] Onboarding flow works
- [ ] Habit selection works
- [ ] Time setting works
- [ ] Habit completion works
- [ ] Streak checking works
- [ ] Help intent works
- [ ] Cancel/Stop intents work

### Edge Cases
- [ ] Invalid habit names
- [ ] Invalid time formats
- [ ] Missing slots
- [ ] Duplicate completions (same day)
- [ ] Streak reset after 48 hours
- [ ] Empty user data
- [ ] S3 errors

### AI Features (if enabled)
- [ ] AI feedback enhancement works
- [ ] AI time parsing works
- [ ] AI coaching messages work
- [ ] Fallback when AI unavailable

### Voice Quality
- [ ] Responses are clear
- [ ] Responses are natural
- [ ] Responses are concise (<20 seconds)
- [ ] Reprompts work correctly

---

## Debugging Tips

### 1. Enable Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 2. Check CloudWatch Logs
- AWS Lambda → Monitor → View logs in CloudWatch
- See all requests and responses
- Debug errors

### 3. Test JSON Manually
```python
# Create test event
event = {
    "version": "1.0",
    "session": {...},
    "request": {...}
}

# Call handler
response = lambda_handler(event, None)
print(json.dumps(response, indent=2))
```

### 4. Use Alexa Developer Console Logs
- Test tab → View logs
- See request/response JSON
- Debug intent recognition

---

## Common Testing Scenarios

### Scenario 1: New User Onboarding
```
1. Launch skill
2. "start setup"
3. "stretch"
4. "2 PM"
5. Verify habit is saved
```

### Scenario 2: Complete Habit
```
1. Launch skill
2. "I did my stretch"
3. Verify streak increments
4. Check feedback message
```

### Scenario 3: Check Progress
```
1. Launch skill
2. "check my streaks"
3. Verify all habits shown
4. Check streak counts
```

### Scenario 4: Multiple Habits
```
1. Set up stretch
2. Set up water
3. Set up eyes
4. Complete all three
5. Check combined progress
```

---

## Performance Testing

### Test Response Times
```python
import time

start = time.time()
response = lambda_handler(event, None)
duration = time.time() - start

print(f"Response time: {duration:.2f}s")
assert duration < 3.0  # Should be under 3 seconds
```

### Test Concurrent Requests
```python
import concurrent.futures

def test_request(event):
    return lambda_handler(event, None)

events = [create_test_event() for _ in range(10)]

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = executor.map(test_request, events)
```

---

## Next Steps

1. **Start with Developer Console** - Easiest way to test
2. **Test on real device** - Verify voice quality
3. **Add unit tests** - Ensure code quality
4. **Test edge cases** - Handle errors gracefully
5. **Monitor in production** - Use CloudWatch logs

---

## Resources

- [Alexa Developer Console](https://developer.amazon.com/alexa/console/ask)
- [ASK SDK Testing](https://github.com/alexa/alexa-skills-kit-sdk-for-python/tree/master/ask-sdk-test)
- [Testing Best Practices](https://developer.amazon.com/en-US/docs/alexa/alexa-skills-kit-sdk-for-python/overview.html)

