"""
Alexa Health Micro-Habits Coach Skill

Enhanced with smart features: auto-streak management, time-aware suggestions,
contextual responses, progress insights, dynamic habit management, and AI integration.
"""

import json
import logging
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

import boto3

from ask_sdk_core.dispatch_components import (
    AbstractExceptionHandler,
    AbstractRequestHandler,
)
from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.utils import is_intent_name, is_request_type

# Configure logging first
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Try to import AI service (optional)
try:
    from ai_service import get_ai_service

    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    logger.info("AI service not available - running without AI enhancements")

# Constants
VALID_HABITS = {"stretch", "water", "eyes"}
DEFAULT_BUCKET = "alexa-habit-coach-data"
DEFAULT_TIME = "14:00"
HABIT_NAMES = {"stretch": "stretch", "water": "drink water", "eyes": "eye breaks"}
HABIT_DESCRIPTIONS = {
    "stretch": "stretching breaks",
    "water": "drinking water",
    "eyes": "eye breaks",
}
MAX_HOUR = 23
MIN_HOUR = 0
STREAK_RESET_HOURS = 48  # Reset streak if not done for 48+ hours
MILESTONE_STREAKS = [7, 14, 30, 60, 100]  # Milestone days for celebrations


@dataclass
class HabitData:
    """Data class for habit configuration with smart streak management"""

    enabled: bool = False
    time: str = "09:00"
    streak: int = 0
    last_done: str | None = None
    best_streak: int = 0
    total_completions: int = 0

    def __post_init__(self) -> None:
        """Validate and normalize data after initialization"""
        if self.streak < 0:
            self.streak = 0
        if self.best_streak < 0:
            self.best_streak = 0
        if self.total_completions < 0:
            self.total_completions = 0
        if not self._is_valid_time(self.time):
            self.time = DEFAULT_TIME
        if self.last_done and not self._is_valid_iso_date(self.last_done):
            self.last_done = None

    @staticmethod
    def _is_valid_time(time_str: str) -> bool:
        """Validate time string is in HH:MM format"""
        try:
            parts = time_str.split(":")
            if len(parts) != 2:
                return False
            hour, minute = int(parts[0]), int(parts[1])
            return MIN_HOUR <= hour <= MAX_HOUR and 0 <= minute <= 59
        except (ValueError, AttributeError):
            return False

    @staticmethod
    def _is_valid_iso_date(date_str: str) -> bool:
        """Validate ISO date string"""
        try:
            datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            return True
        except (ValueError, AttributeError):
            return False

    def is_completed_today(self) -> bool:
        """Check if habit was completed today"""
        if not self.last_done:
            return False
        try:
            last_done_dt = datetime.fromisoformat(self.last_done.replace("Z", "+00:00"))
            now = datetime.now(timezone.utc)
            return last_done_dt.date() == now.date()
        except (ValueError, AttributeError):
            return False

    def check_and_reset_streak(self) -> bool:
        """Check if streak should be reset (not done for 48+ hours)"""
        if not self.last_done or not self.enabled:
            return False

        try:
            last_done_dt = datetime.fromisoformat(self.last_done.replace("Z", "+00:00"))
            now = datetime.now(timezone.utc)
            hours_since = (now - last_done_dt).total_seconds() / 3600

            if hours_since >= STREAK_RESET_HOURS and self.streak > 0:
                self.streak = 0
                return True
        except (ValueError, AttributeError):
            pass

        return False

    def update_best_streak(self) -> None:
        """Update best streak if current streak is higher"""
        if self.streak > self.best_streak:
            self.best_streak = self.streak


@dataclass
class UserData:
    """Data class for user configuration with enhanced tracking"""

    habits: dict[str, HabitData] = field(
        default_factory=lambda: {
            name: HabitData(time=time)
            for name, time in [
                ("stretch", "09:00"),
                ("water", "14:00"),
                ("eyes", "16:00"),
            ]
        }
    )
    onboarding_complete: bool = False
    daily_streak: int = 0
    total_days: int = 0
    last_active: str | None = None
    achievements: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate and normalize data after initialization"""
        self.habits = {k: v for k, v in self.habits.items() if k in VALID_HABITS}
        for habit_name in VALID_HABITS:
            if habit_name not in self.habits:
                self.habits[habit_name] = HabitData()
        if self.daily_streak < 0:
            self.daily_streak = 0
        if self.total_days < 0:
            self.total_days = 0
        if not isinstance(self.achievements, list):
            self.achievements = []

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "habits": {
                name: {
                    "enabled": data.enabled,
                    "time": data.time,
                    "streak": data.streak,
                    "last_done": data.last_done,
                    "best_streak": data.best_streak,
                    "total_completions": data.total_completions,
                }
                for name, data in self.habits.items()
            },
            "onboarding_complete": self.onboarding_complete,
            "daily_streak": self.daily_streak,
            "total_days": self.total_days,
            "last_active": self.last_active,
            "achievements": self.achievements,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "UserData":
        """Create UserData from dictionary with validation"""
        if not isinstance(data, dict):
            return cls()

        habits = {}
        habits_data = data.get("habits", {})
        if isinstance(habits_data, dict):
            for name, habit_data in habits_data.items():
                if name in VALID_HABITS and isinstance(habit_data, dict):
                    try:
                        habits[name] = HabitData(
                            enabled=bool(habit_data.get("enabled", False)),
                            time=str(habit_data.get("time", DEFAULT_TIME)),
                            streak=int(habit_data.get("streak", 0)),
                            last_done=habit_data.get("last_done")
                            if habit_data.get("last_done")
                            else None,
                            best_streak=int(habit_data.get("best_streak", 0)),
                            total_completions=int(
                                habit_data.get("total_completions", 0)
                            ),
                        )
                    except (ValueError, TypeError, AttributeError) as e:
                        logger.warning(
                            "Invalid habit data for %s: %s, using defaults", name, e
                        )
                        habits[name] = HabitData()

        return cls(
            habits=habits,
            onboarding_complete=bool(data.get("onboarding_complete", False)),
            daily_streak=int(data.get("daily_streak", 0)),
            total_days=int(data.get("total_days", 0)),
            last_active=data.get("last_active"),
            achievements=data.get("achievements", []),
        )


class HabitCoachStorage:
    """Manages persistent user data storage using S3"""

    __slots__ = ("bucket_name", "s3_client")

    def __init__(self, s3_client: Any | None = None, bucket_name: str = DEFAULT_BUCKET):
        self.s3_client = s3_client or boto3.client("s3")
        self.bucket_name = bucket_name

    def _get_user_key(self, user_id: str) -> str:
        """Generate S3 key for user data"""
        if not user_id or not isinstance(user_id, str):
            raise ValueError("user_id must be a non-empty string")
        safe_user_id = user_id.replace("/", "_").replace("\\", "_")
        return f"users/{safe_user_id}.json"

    def load_user_data(self, user_id: str) -> UserData:
        """Load user data from S3 with error handling"""
        if not user_id:
            logger.warning("Empty user_id provided, returning default data")
            return UserData()

        try:
            key = self._get_user_key(user_id)
            response = self.s3_client.get_object(Bucket=self.bucket_name, Key=key)
            body = response.get("Body")
            if not body:
                logger.warning("Empty response body for user %s", user_id)
                return UserData()

            content = body.read().decode("utf-8")
            if not content:
                logger.warning("Empty content for user %s", user_id)
                return UserData()

            data = json.loads(content)
            user_data = UserData.from_dict(data)
            # Smart streak management on load
            self._check_and_reset_streaks(user_data)
            return user_data
        except json.JSONDecodeError as e:
            logger.error("Invalid JSON for user %s: %s", user_id, e)
            return UserData()
        except Exception as e:  # noqa: BLE001
            logger.info("Loading default user data for %s: %s", user_id, e)
            return UserData()

    def _check_and_reset_streaks(self, user_data: UserData) -> None:
        """Check and reset streaks that haven't been done in 48+ hours"""
        for habit in user_data.habits.values():
            if habit.check_and_reset_streak():
                logger.info("Streak reset for habit due to inactivity")

    def save_user_data(self, user_id: str, data: UserData) -> None:
        """Save user data to S3 with error handling"""
        if not user_id:
            logger.error("Cannot save data: user_id is empty")
            return

        if not isinstance(data, UserData):
            logger.error("Cannot save data: invalid UserData object")
            return

        try:
            # Update last active timestamp
            data.last_active = datetime.now(timezone.utc).isoformat()
            key = self._get_user_key(user_id)
            json_data = json.dumps(data.to_dict(), indent=2)
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=key,
                Body=json_data,
                ContentType="application/json",
            )
        except Exception as e:
            # Check for NoSuchBucket error
            error_code = getattr(e, "response", {}).get("Error", {}).get("Code", "")
            error_message = str(e)
            
            if "NoSuchBucket" in error_code or "NoSuchBucket" in error_message:
                logger.warning(
                    "S3 bucket '%s' does not exist. "
                    "Create it via AWS Console: https://s3.console.aws.amazon.com/s3/buckets?region=us-east-2 "
                    "Or run: ./setup_s3.sh",
                    self.bucket_name,
                )
            elif "AccessDenied" in error_code or "AccessDenied" in error_message:
                logger.warning(
                    "Access denied to S3 bucket '%s'. "
                    "Check Lambda execution role has s3:PutObject permission.",
                    self.bucket_name,
                )
            else:
                logger.exception("Failed to save user data")


# Global storage instance
habit_coach = HabitCoachStorage()


def get_user_id(handler_input: HandlerInput) -> str:
    """Extract user ID from handler input with validation"""
    try:
        session = handler_input.request_envelope.session
        if not session or not session.user:
            logger.warning("Missing session or user in request")
            return "anonymous"
        user_id = session.user.user_id
        if not user_id:
            logger.warning("Empty user_id in session")
            return "anonymous"
        return user_id
    except (AttributeError, KeyError) as e:
        logger.warning("Error extracting user_id: %s", e)
        return "anonymous"


def get_slot_value(handler_input: HandlerInput, slot_name: str) -> str | None:
    """Extract slot value from handler input with validation"""
    try:
        request = handler_input.request_envelope.request
        if not request or not hasattr(request, "intent"):
            return None

        intent = request.intent
        if not intent or not hasattr(intent, "slots"):
            return None

        slots = intent.slots
        if not slots or not isinstance(slots, dict):
            return None

        slot = slots.get(slot_name)
        if not slot or not hasattr(slot, "value"):
            return None

        value = slot.value
        return str(value).strip() if value else None
    except (AttributeError, KeyError, TypeError) as e:
        logger.warning("Error extracting slot value '%s': %s", slot_name, e)
        return None


def get_session_attributes(handler_input: HandlerInput) -> dict[str, Any]:
    """Get session attributes with validation"""
    try:
        attributes_manager = handler_input.attributes_manager
        if not attributes_manager:
            return {}
        session_attr = attributes_manager.session_attributes
        return session_attr if isinstance(session_attr, dict) else {}
    except (AttributeError, KeyError) as e:
        logger.warning("Error getting session attributes: %s", e)
        return {}


def build_response(
    handler_input: HandlerInput, speak: str, reprompt: str | None = None
) -> Any:
    """Helper to build response with consistent pattern and validation"""
    if not speak or not speak.strip():
        speak = "I'm sorry, I didn't understand. Please try again."
        logger.warning("Empty speak output, using default message")

    try:
        builder = handler_input.response_builder.speak(speak)
        if reprompt and reprompt.strip():
            builder = builder.ask(reprompt)
        return builder.response
    except Exception as e:  # noqa: BLE001
        logger.error("Error building response: %s", e)
        return handler_input.response_builder.speak(
            "Sorry, something went wrong. Please try again."
        ).response


def get_streak_feedback(
    streak: int,
    is_milestone: bool = False,
    habit_name: str | None = None,
    user_data: Any = None,
) -> str:
    """Generate smart motivational feedback with optional AI enhancement"""
    # Base feedback
    if streak == 0:
        base = "Great job starting!"
    elif streak == 1:
        base = "Excellent! You're on day one. Keep the momentum going!"
    elif streak < 5:
        base = f"Awesome! That's {streak} days in a row. You're building a great habit!"
    elif streak < 10:
        base = f"Impressive! {streak} days strong. You're really committed!"
    elif streak < 30:
        base = f"Outstanding! {streak} days in a row. You're making this a lifestyle!"
    elif is_milestone:
        base = (
            f"🎉 Incredible milestone! {streak} days! "
            "You're an inspiration. Keep going!"
        )
    else:
        base = f"🔥 Phenomenal! {streak} day streak! You're unstoppable!"

    # Try to enhance with AI if available
    if AI_AVAILABLE and habit_name and user_data:
        try:
            ai = get_ai_service()
            if ai:
                enhanced = ai.enhance_feedback(base, streak, habit_name, user_data)
                if enhanced and len(enhanced) < 200:  # Ensure reasonable length
                    return enhanced
        except Exception as e:
            logger.warning("AI feedback enhancement failed: %s", e)

    return base


def get_time_based_suggestion() -> str | None:
    """Get time-aware habit suggestion"""
    now = datetime.now(timezone.utc)
    hour = now.hour

    if 6 <= hour < 10:
        return "stretch"
    if 10 <= hour < 14:
        return "water"
    if 14 <= hour < 18:
        return "eyes"
    if 18 <= hour < 22:
        return "stretch"
    return None


def get_contextual_greeting(user_data: UserData) -> str:
    """Generate contextual greeting based on user's progress"""
    active_count = sum(1 for h in user_data.habits.values() if h.enabled)
    total_streaks = sum(h.streak for h in user_data.habits.values())

    if active_count == 0:
        return "Welcome back! Ready to start building healthy habits?"
    if total_streaks == 0:
        return "Welcome back! Let's get your first streak going today!"
    if total_streaks < 5:
        return "Welcome back! I see you're just getting started. Keep it up!"
    if total_streaks < 20:
        return "Welcome back! You're making great progress. Let's keep the momentum!"
    return "Welcome back, habit champion! You're doing amazing!"


def check_milestone(
    streak: int, achievements: list[str]
) -> tuple[str | None, list[str]]:
    """Check if streak hits a milestone and return celebration message"""
    for milestone in MILESTONE_STREAKS:
        achievement_key = f"streak_{milestone}"
        if streak == milestone and achievement_key not in achievements:
            achievements.append(achievement_key)
            return (
                f"🎉 Milestone alert! You've reached {milestone} days! "
                "This is a huge achievement. Keep going!",
                achievements,
            )
    return None, achievements


def parse_time(time_str: str | None) -> str | None:
    """Enhanced time parsing with natural language support and optional AI"""
    if not time_str or not isinstance(time_str, str) or not time_str.strip():
        return None

    try:
        time_lower = time_str.lower().strip()

        # Try AI parsing first for complex expressions
        if AI_AVAILABLE:
            try:
                ai = get_ai_service()
                if ai:
                    ai_time = ai.parse_natural_time(time_str)
                    if ai_time:
                        # Validate AI result
                        parts = ai_time.split(":")
                        if len(parts) == 2:
                            hour, minute = int(parts[0]), int(parts[1])
                            if MIN_HOUR <= hour <= MAX_HOUR and 0 <= minute <= 59:
                                return ai_time
            except Exception as e:
                logger.debug("AI time parsing failed, using fallback: %s", e)

        # Fallback to rule-based parsing
        time_mappings = {
            "morning": "09:00",
            "mid morning": "10:00",
            "noon": "12:00",
            "lunch": "12:30",
            "afternoon": "14:00",
            "mid afternoon": "15:00",
            "evening": "18:00",
            "night": "20:00",
        }

        for key, value in time_mappings.items():
            if key in time_lower:
                return value

        # Extract hour
        hour_str = time_lower.split(":")[0].replace("pm", "").replace("am", "").strip()
        if not hour_str:
            return None

        hour = int(hour_str)

        if hour < 1 or hour > 12:
            logger.warning("Invalid hour value: %s", hour)
            return None

        # Handle AM/PM
        if "pm" in time_lower and hour != 12:
            hour += 12
        elif "am" in time_lower and hour == 12:
            hour = 0

        if not MIN_HOUR <= hour <= MAX_HOUR:
            logger.warning("Hour out of range after conversion: %s", hour)
            return None

        return f"{hour:02d}:00"
    except (ValueError, AttributeError, IndexError) as e:
        logger.warning("Time parsing failed for '%s': %s", time_str, e)
        return None


def normalize_habit_name(habit_name: str | None) -> str | None:
    """Normalize and validate habit name"""
    if not habit_name:
        return None

    if not isinstance(habit_name, str):
        return None

    normalized = habit_name.lower().strip()
    return normalized if normalized in VALID_HABITS else None


def get_progress_insights(user_data: UserData) -> str:
    """Generate smart progress insights"""
    active_habits = [h for h in user_data.habits.values() if h.enabled]
    if not active_habits:
        return ""

    best_streak = max((h.best_streak for h in active_habits), default=0)
    total_completions = sum(h.total_completions for h in active_habits)

    insights = []

    if best_streak > 0:
        insights.append(f"Your best streak was {best_streak} days")

    if total_completions > 0:
        insights.append(f"You've completed habits {total_completions} times total")

    if user_data.total_days > 0:
        avg_per_day = (
            total_completions / user_data.total_days if user_data.total_days > 0 else 0
        )
        if avg_per_day > 1.5:
            insights.append("You're averaging more than one habit per day - excellent!")

    return ". ".join(insights) if insights else ""


class LaunchRequestHandler(AbstractRequestHandler):
    """Handle skill launch with smart contextual greeting"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the launch request"""
        user_id = get_user_id(handler_input)
        if user_id and user_id != "anonymous":
            try:
                user_data = habit_coach.load_user_data(user_id)
                greeting = get_contextual_greeting(user_data)
                suggestion = get_time_based_suggestion()

                if suggestion and not user_data.habits[suggestion].enabled:
                    speak = (
                        f"{greeting} "
                        f"Since it's a good time for {HABIT_DESCRIPTIONS[suggestion]}, "
                        f"would you like to set up '{HABIT_NAMES[suggestion]}'? "
                        "Or say 'check my streaks' to see your progress."
                    )
                else:
                    speak = (
                        f"{greeting} "
                        "You can say 'start setup' to configure reminders, "
                        "'check my streaks' to see progress, or 'help' for options."
                    )
            except Exception:  # noqa: BLE001
                speak = (
                    "Welcome to Health Micro-Habits Coach! "
                    "You can say 'start setup' to configure your reminders, "
                    "'check my streaks' to hear your progress, or 'help' for options."
                )
        else:
            speak = (
                "Welcome to Health Micro-Habits Coach! "
                "You can say 'start setup' to configure your reminders, "
                "'check my streaks' to hear your progress, or 'help' for options."
            )

        return build_response(handler_input, speak, speak)


class OnboardingStartIntentHandler(AbstractRequestHandler):
    """Start the onboarding/setup process"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("OnboardingStartIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the onboarding start intent"""
        user_id = get_user_id(handler_input)
        if not user_id or user_id == "anonymous":
            speak = "I'm having trouble identifying you. Please try again later."
            return build_response(handler_input, speak, speak)

        try:
            user_data = habit_coach.load_user_data(user_id)
            user_data.onboarding_complete = False
            habit_coach.save_user_data(user_id, user_data)

            # Smart suggestion based on time
            suggestion = get_time_based_suggestion()
            if suggestion and not user_data.habits[suggestion].enabled:
                habit_options = ", ".join(f"'{name}'" for name in HABIT_NAMES.values())
                speak = (
                    f"Great! Let's set up your micro-habits. "
                    f"Since it's a good time for {HABIT_DESCRIPTIONS[suggestion]}, "
                    f"I'd suggest starting with '{HABIT_NAMES[suggestion]}'. "
                    f"Or choose any habit: {habit_options}."
                )
            else:
                habit_options = ", ".join(f"'{name}'" for name in HABIT_NAMES.values())
                speak = (
                    f"Great! Let's set up your micro-habits. "
                    f"Which habit do you want to start with? "
                    f"Say {habit_options}."
                )
            return build_response(handler_input, speak, speak)
        except Exception as e:  # noqa: BLE001
            logger.error("Error in onboarding start: %s", e)
            speak = "I'm having trouble starting setup. Please try again."
            return build_response(handler_input, speak, speak)


class HabitSelectIntentHandler(AbstractRequestHandler):
    """User selects a habit during onboarding"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("HabitSelectIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the habit selection intent"""
        habit_name = normalize_habit_name(get_slot_value(handler_input, "habit"))

        if not habit_name:
            habit_options = ", ".join(f"'{name}'" for name in HABIT_NAMES.values())
            speak = f"I didn't catch that. Please say {habit_options}."
            return build_response(handler_input, speak, speak)

        try:
            session_attr = get_session_attributes(handler_input)
            session_attr["current_habit"] = habit_name
            session_attr["onboarding_step"] = "set_time"

            # Smart time suggestion based on habit type
            suggested_times = {
                "stretch": "morning or evening",
                "water": "throughout the day",
                "eyes": "afternoon",
            }
            suggestion = suggested_times.get(habit_name, "a time that works for you")

            speak = (
                f"Perfect choice! {habit_name.title()} is great for your health. "
                f"Now, what time do you want {habit_name} reminders? "
                f"I'd suggest {suggestion}, but you can say any time like '2 PM' or '9 in the morning'."
            )
            return build_response(handler_input, speak, speak)
        except Exception as e:  # noqa: BLE001
            logger.error("Error in habit selection: %s", e)
            speak = "I'm having trouble processing that. Please try again."
            return build_response(handler_input, speak, speak)


class SetHabitTimeIntentHandler(AbstractRequestHandler):
    """Set reminder time for selected habit"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("SetHabitTimeIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the set habit time intent"""
        user_id = get_user_id(handler_input)
        if not user_id or user_id == "anonymous":
            speak = "I'm having trouble identifying you. Please try again."
            return build_response(handler_input, speak, speak)

        try:
            session_attr = get_session_attributes(handler_input)
            habit_name = session_attr.get("current_habit")

            if not habit_name or habit_name not in VALID_HABITS:
                speak = (
                    "Let's start over. Say 'start setup' to configure your first habit."
                )
                return build_response(handler_input, speak, speak)

            time_slot = get_slot_value(handler_input, "time")
            habit_time = parse_time(time_slot) if time_slot else DEFAULT_TIME

            if not habit_time:
                habit_time = DEFAULT_TIME
                logger.warning("Failed to parse time '%s', using default", time_slot)

            user_data = habit_coach.load_user_data(user_id)

            if habit_name not in user_data.habits:
                logger.error("Habit '%s' not found in user data", habit_name)
                speak = "I'm having trouble saving that. Please try again."
                return build_response(handler_input, speak, speak)

            habit = user_data.habits[habit_name]
            habit.enabled = True
            habit.time = habit_time
            user_data.onboarding_complete = True

            habit_coach.save_user_data(user_id, user_data)

            # Check for other habits to suggest
            other_habits = [
                name
                for name in VALID_HABITS
                if name != habit_name and not user_data.habits[name].enabled
            ]

            if other_habits:
                next_habit = HABIT_NAMES[other_habits[0]]
                speak = (
                    f"{habit_name.title()} reminders set for {habit_time}. "
                    f"Would you like to add '{next_habit}' next? "
                    "Or say 'check my streaks' to see your progress."
                )
            else:
                speak = (
                    f"{habit_name.title()} reminders set for {habit_time}. "
                    "You're all set! Say 'check my streaks' to see your progress."
                )

            return build_response(
                handler_input, speak, "What would you like to do next?"
            )
        except Exception as e:  # noqa: BLE001
            logger.error("Error setting habit time: %s", e)
            speak = "I'm having trouble saving that. Please try again."
            return build_response(handler_input, speak, speak)


class CompleteHabitIntentHandler(AbstractRequestHandler):
    """Mark a habit as completed with smart streak management"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("CompleteHabitIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the complete habit intent"""
        user_id = get_user_id(handler_input)
        if not user_id or user_id == "anonymous":
            speak = "I'm having trouble identifying you. Please try again."
            return build_response(handler_input, speak, speak)

        habit_name = normalize_habit_name(get_slot_value(handler_input, "habit"))

        if not habit_name:
            speak = "I didn't catch which habit you completed. Please try again."
            return build_response(handler_input, speak, speak)

        try:
            user_data = habit_coach.load_user_data(user_id)

            if habit_name not in user_data.habits:
                speak = (
                    f"I don't have {habit_name} set up for you yet. "
                    "Say 'start setup' to add it."
                )
                return build_response(
                    handler_input, speak, "What else can I help with?"
                )

            habit = user_data.habits[habit_name]

            # Check if already completed today
            if habit.is_completed_today():
                speak = (
                    f"You've already completed {habit_name} today! "
                    "Great job staying consistent."
                )
                return build_response(
                    handler_input, speak, "What else can I help with?"
                )

            # Check if habit is enabled
            if not habit.enabled:
                speak = (
                    f"{habit_name.title()} isn't set up yet. "
                    "Say 'start setup' to configure your reminders."
                )
                return build_response(
                    handler_input, speak, "What else can I help with?"
                )

            # Check for streak reset
            streak_was_reset = habit.check_and_reset_streak()
            if streak_was_reset:
                logger.info("Streak was reset for %s due to inactivity", habit_name)

            # Update habit completion
            now = datetime.now(timezone.utc).isoformat()
            was_first_time = habit.streak == 0
            old_streak = habit.streak

            habit.last_done = now
            habit.streak += 1
            habit.total_completions += 1
            habit.update_best_streak()
            user_data.daily_streak += 1
            user_data.total_days += 1

            # Check for milestone
            milestone_msg, updated_achievements = check_milestone(
                habit.streak, user_data.achievements
            )
            user_data.achievements = updated_achievements

            # Try AI coaching for milestones
            if milestone_msg and AI_AVAILABLE:
                try:
                    ai = get_ai_service()
                    if ai:
                        coaching = ai.generate_coaching_message(
                            user_data, "milestone_reached"
                        )
                        if coaching:
                            milestone_msg = coaching
                except Exception:
                    pass  # Use default milestone message

            # Generate feedback with optional AI enhancement
            is_milestone = milestone_msg is not None
            feedback = get_streak_feedback(
                habit.streak, is_milestone, habit_name, user_data
            )

            habit_coach.save_user_data(user_id, user_data)

            # Build response
            if milestone_msg:
                speak = f"{habit_name.title()} done! {milestone_msg} {feedback}"
            elif streak_was_reset:
                # Try AI coaching message for streak recovery
                if AI_AVAILABLE:
                    try:
                        ai = get_ai_service()
                        if ai:
                            coaching = ai.generate_coaching_message(
                                user_data, "streak_broken"
                            )
                            if coaching:
                                speak = f"{habit_name.title()} done! {coaching}"
                            else:
                                speak = f"{habit_name.title()} done! You're back on track! {feedback}"
                        else:
                            speak = f"{habit_name.title()} done! You're back on track! {feedback}"
                    except Exception:
                        speak = f"{habit_name.title()} done! You're back on track! {feedback}"
                else:
                    speak = (
                        f"{habit_name.title()} done! You're back on track! {feedback}"
                    )
            elif was_first_time:
                speak = (
                    f"{habit_name.title()} done! {feedback} "
                    "This is the start of something great!"
                )
            else:
                speak = f"{habit_name.title()} done! {feedback}"

            # Add progress insight if significant
            if habit.streak == old_streak + 1 and habit.streak % 5 == 0:
                speak += (
                    f" You've completed this {habit.total_completions} times total!"
                )

            return build_response(handler_input, speak, "What else can I help with?")
        except Exception as e:  # noqa: BLE001
            logger.error("Error completing habit: %s", e)
            speak = "I'm having trouble recording that. Please try again."
            return build_response(handler_input, speak, speak)


class CheckStreaksIntentHandler(AbstractRequestHandler):
    """Report current streaks and progress with smart insights"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("CheckStreaksIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the check streaks intent"""
        user_id = get_user_id(handler_input)
        if not user_id or user_id == "anonymous":
            speak = "I'm having trouble identifying you. Please try again."
            return build_response(handler_input, speak, speak)

        try:
            user_data = habit_coach.load_user_data(user_id)

            active_habits = {
                name: data for name, data in user_data.habits.items() if data.enabled
            }

            if not active_habits:
                speak = "You haven't set up any habits yet. Say 'start setup' to get started."
            else:
                streaks = []
                for name, data in active_habits.items():
                    status = "✅" if data.is_completed_today() else "⏳"
                    best = (
                        f" (best: {data.best_streak})" if data.best_streak > 0 else ""
                    )
                    streaks.append(f"{name}: {data.streak} days{best} {status}")

                speak = f"Here's your progress: {'. '.join(streaks)}. "
                speak += f"Total days active: {user_data.total_days}."

                # Add insights
                insights = get_progress_insights(user_data)
                if insights:
                    speak += f" {insights}."

                # Add encouragement
                total_streaks = sum(h.streak for h in active_habits.values())
                if total_streaks == 0:
                    speak += " Ready to start your first streak today?"
                elif total_streaks < 5:
                    speak += " You're building momentum - keep it up!"
                else:
                    speak += " Keep up the amazing work!"

            return build_response(handler_input, speak, "Need anything else?")
        except Exception as e:  # noqa: BLE001
            logger.error("Error checking streaks: %s", e)
            speak = "I'm having trouble retrieving your progress. Please try again."
            return build_response(handler_input, speak, speak)


class HelpIntentHandler(AbstractRequestHandler):
    """Provide contextual help"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the help intent"""
        speak = (
            "Here's what you can do: "
            "'start setup' to configure habits, "
            "'I did my stretch' to mark complete, "
            "'check streaks' to see progress, "
            "or 'help' anytime for this menu."
        )
        return build_response(handler_input, speak, speak)


class CancelAndStopIntentHandler(AbstractRequestHandler):
    """Handle session closure"""

    def can_handle(self, handler_input: HandlerInput) -> bool:
        """Check if this handler can process the request"""
        return any(
            [
                is_intent_name("AMAZON.CancelIntent")(handler_input),
                is_intent_name("AMAZON.StopIntent")(handler_input),
            ]
        )

    def handle(self, handler_input: HandlerInput) -> Any:
        """Handle the cancel or stop intent"""
        user_id = get_user_id(handler_input)
        if user_id and user_id != "anonymous":
            try:
                user_data = habit_coach.load_user_data(user_id)
                total_streaks = sum(h.streak for h in user_data.habits.values())
                if total_streaks > 0:
                    speak = (
                        f"Great job on your habits! "
                        f"You're maintaining {total_streaks} total streak days. "
                        "See you next time!"
                    )
                else:
                    speak = "Great job on your habits! See you next time."
            except Exception:  # noqa: BLE001
                speak = "Great job on your habits! See you next time."
        else:
            speak = "Great job on your habits! See you next time."

        try:
            return handler_input.response_builder.speak(speak).build()
        except Exception as e:  # noqa: BLE001
            logger.error("Error building stop response: %s", e)
            return handler_input.response_builder.speak(speak).response


class CatchAllExceptionHandler(AbstractExceptionHandler):
    """Catch all exceptions"""

    def can_handle(
        self,
        handler_input: HandlerInput,
        exception: Exception,  # noqa: ARG002
    ) -> bool:
        """Check if this handler can process the exception"""
        return True

    def handle(
        self,
        handler_input: HandlerInput,
        exception: Exception,  # noqa: ARG002
    ) -> Any:
        """Handle any unhandled exception"""
        logger.exception("Unhandled exception in skill")
        speak = "Sorry, I had trouble doing what you asked. Please try again."
        return build_response(handler_input, speak, speak)


# Skill Builder
sb = SkillBuilder()

# Register handlers
handlers = [
    LaunchRequestHandler(),
    OnboardingStartIntentHandler(),
    HabitSelectIntentHandler(),
    SetHabitTimeIntentHandler(),
    CompleteHabitIntentHandler(),
    CheckStreaksIntentHandler(),
    HelpIntentHandler(),
    CancelAndStopIntentHandler(),
]

for handler in handlers:
    sb.add_request_handler(handler)

sb.add_exception_handler(CatchAllExceptionHandler())


def lambda_handler(event: dict[str, Any], context: Any) -> Any:
    """Main Lambda handler with error handling"""
    try:
        return sb.lambda_handler()(event, context)
    except Exception:  # noqa: BLE001
        logger.exception("Critical error in lambda_handler")
        return {
            "version": "1.0",
            "response": {
                "outputSpeech": {
                    "type": "PlainText",
                    "text": (
                        "Sorry, I'm experiencing technical difficulties. "
                        "Please try again later."
                    ),
                },
                "shouldEndSession": True,
            },
        }
