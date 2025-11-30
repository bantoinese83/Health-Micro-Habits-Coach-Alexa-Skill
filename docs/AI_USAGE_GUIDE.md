# AI Usage in Alexa Habit Coach

## 🤖 Overview

Your Alexa skill uses **AI (Google Gemini or OpenAI)** to enhance user interactions with personalized, natural language responses. AI is **optional** - the skill works perfectly without it, but AI makes responses more engaging and personalized.

## 🎯 Where AI is Used

### 1. **Enhanced Feedback Messages** (When Completing Habits)

**Location:** `CompleteHabitIntentHandler` → `get_streak_feedback()`

**What it does:**
- Takes base feedback like "Awesome! That's 5 days in a row"
- Enhances it with AI to be more personal and motivating
- Considers user's overall progress and habits

**Example:**
```python
# Base feedback
base = "Awesome! That's 5 days in a row. You're building a great habit!"

# AI-enhanced (if available)
enhanced = ai.enhance_feedback(base, streak=5, habit_name="stretch", user_data=user_data)
# Result: "You're crushing it! 5 days of stretching - your body will thank you!"
```

**Code:**
```432:436:lambda_function.py
            ai = get_ai_service()
            if ai:
                enhanced = ai.enhance_feedback(base, streak, habit_name, user_data)
                if enhanced and len(enhanced) < 200:  # Ensure reasonable length
                    return enhanced
```

### 2. **Natural Language Time Parsing** (Setting Habit Times)

**Location:** `SetHabitTimeIntentHandler` → `parse_time()`

**What it does:**
- Parses natural language time expressions like "after lunch", "mid afternoon"
- Converts them to HH:MM format (e.g., "13:30", "15:00")
- Falls back to standard parsing if AI unavailable

**Example:**
```python
# User says: "remind me after lunch"
time_str = "after lunch"

# AI parses it
ai_time = ai.parse_natural_time(time_str)  # Returns "13:30"
```

**Code:**
```502:510:lambda_function.py
                ai = get_ai_service()
                if ai:
                    ai_time = ai.parse_natural_time(time_str)
                    if ai_time:
                        # Validate AI result
                        parts = ai_time.split(":")
                        if len(parts) == 2:
                            hour, minute = int(parts[0]), int(parts[1])
```

### 3. **Milestone Celebration Messages** (Reaching Milestones)

**Location:** `CompleteHabitIntentHandler` → When milestone is reached

**What it does:**
- Generates personalized celebration messages for milestones (7, 14, 30, 100 days)
- Makes achievements feel special and unique
- Considers user's overall progress

**Example:**
```python
# User reaches 30-day milestone
coaching = ai.generate_coaching_message(user_data, "milestone_reached")
# Result: "30 days! You've transformed this into a true lifestyle. Incredible dedication!"
```

**Code:**
```880:886:lambda_function.py
                    ai = get_ai_service()
                    if ai:
                        coaching = ai.generate_coaching_message(
                            user_data, "milestone_reached"
                        )
                        if coaching:
                            milestone_msg = coaching
```

### 4. **Streak Recovery Messages** (When Streak Resets)

**Location:** `CompleteHabitIntentHandler` → When streak is reset

**What it does:**
- Provides encouraging messages when user's streak was reset
- Helps users get back on track without being preachy
- Motivates without pressure

**Example:**
```python
# User's streak was reset (missed >24 hours)
coaching = ai.generate_coaching_message(user_data, "streak_broken")
# Result: "No worries! Every fresh start is a chance to build something great. You've got this!"
```

**Code:**
```905:911:lambda_function.py
                        ai = get_ai_service()
                        if ai:
                            coaching = ai.generate_coaching_message(
                                user_data, "streak_broken"
                            )
                            if coaching:
                                speak = f"{habit_name.title()} done! {coaching}"
```

## 🔧 How AI Service Works

### Initialization

**Location:** `ai_service.py` → `AIService.__init__()`

**Process:**
1. Checks for API keys in environment variables:
   - `GEMINI_API_KEY` for Google Gemini
   - `OPENAI_API_KEY` for OpenAI
2. Selects provider based on `AI_PROVIDER` env var (default: "gemini")
3. Initializes client (Gemini or OpenAI)
4. Falls back gracefully if unavailable

**Code:**
```51:92:ai_service.py
    def __init__(self, provider: str = "gemini"):
        """
        Initialize AI service

        Args:
            provider: "gemini" or "openai"
        """
        self.provider = provider.lower()
        self.gemini_client = None
        self.gemini_model = None  # For old SDK compatibility
        self.openai_client = None
        self.enabled = False
        self.use_new_gemini_sdk = GEMINI_NEW_SDK if GEMINI_AVAILABLE else False

        # Get API keys from environment
        gemini_key = os.environ.get("GEMINI_API_KEY")
        openai_key = os.environ.get("OPENAI_API_KEY")

        if self.provider == "gemini" and GEMINI_AVAILABLE and gemini_key:
            try:
                if self.use_new_gemini_sdk and google_genai:
                    # New google-genai SDK
                    self.gemini_client = google_genai.Client(api_key=gemini_key)
                    self.enabled = True
                    logger.info("Gemini AI service initialized (new SDK)")
                elif genai:
                    # Old google-generativeai SDK (backward compatibility)
                    genai.configure(api_key=gemini_key)
                    self.gemini_model = genai.GenerativeModel("gemini-pro")
                    self.enabled = True
                    logger.info("Gemini AI service initialized (legacy SDK)")
            except Exception as e:
                logger.warning("Failed to initialize Gemini: %s", e)
        elif self.provider == "openai" and OPENAI_AVAILABLE and openai_key:
            try:
                self.openai_client = OpenAI(api_key=openai_key)
                self.enabled = True
                logger.info("OpenAI service initialized")
            except Exception as e:
                logger.warning("Failed to initialize OpenAI: %s", e)
        else:
            logger.info("AI service disabled - no API key or library not available")
```

### AI Models Used

**Google Gemini:**
- Model: `gemini-2.5-flash` (new SDK) or `gemini-pro` (legacy SDK)
- Temperature: 0.7 (balanced creativity)
- Max tokens: 50-150 (brief responses for voice)

**OpenAI:**
- Model: `gpt-4o` (latest)
- Temperature: 0.7
- Max tokens: 50-150

### Context-Aware Prompts

AI receives context about:
- User's active habits
- Current streak lengths
- Total completions
- Best streaks
- Time of day
- Overall progress

**Code:**
```194:217:ai_service.py
    def _format_context(self, context: dict[str, Any]) -> str:
        """Format context for AI prompt"""
        parts = []

        if "habits" in context:
            habits_info = []
            for name, data in context["habits"].items():
                if data.get("enabled"):
                    status = (
                        "completed today" if data.get("completed_today") else "pending"
                    )
                    habits_info.append(
                        f"- {name}: {data.get('streak', 0)} day streak, {status}"
                    )
            if habits_info:
                parts.append("Active habits:\n" + "\n".join(habits_info))

        if "total_days" in context:
            parts.append(f"Total active days: {context['total_days']}")

        if "time_of_day" in context:
            parts.append(f"Current time: {context['time_of_day']}")

        return "\n".join(parts) if parts else "No active habits yet."
```

## 🛡️ Graceful Degradation

**Key Feature:** AI is **completely optional**

- ✅ Skill works perfectly without AI
- ✅ Falls back to base responses if AI unavailable
- ✅ No errors or failures
- ✅ Seamless user experience

**Example:**
```python
# Always has a fallback
base = "Awesome! That's 5 days in a row."
enhanced = ai.enhance_feedback(base, ...) if ai else base
return enhanced if enhanced else base  # Always returns something
```

## 📊 AI Usage Summary

| Feature | When Used | AI Enhancement |
|---------|-----------|----------------|
| **Habit Completion** | Every time user completes habit | Personalizes feedback based on streak & progress |
| **Time Setting** | When user sets habit time | Parses natural language ("after lunch" → "13:30") |
| **Milestones** | 7, 14, 30, 100 day streaks | Generates unique celebration messages |
| **Streak Reset** | When streak breaks (>24h gap) | Provides encouraging recovery messages |

## 🔑 Environment Variables

**For Lambda:**
```bash
GEMINI_API_KEY=your-gemini-api-key
# OR
OPENAI_API_KEY=your-openai-api-key

# Optional: Choose provider
AI_PROVIDER=gemini  # or "openai"
```

**Set in Lambda Console:**
1. Lambda function → Configuration → Environment variables
2. Add `GEMINI_API_KEY` or `OPENAI_API_KEY`
3. Add `AI_PROVIDER` (optional, defaults to "gemini")

## 💡 Best Practices

1. **Always have fallbacks** - AI responses are optional
2. **Keep responses brief** - Max 200 characters for voice
3. **Validate AI output** - Check format and length
4. **Log errors gracefully** - Don't break user experience
5. **Use context wisely** - Provide relevant user data

## 🎯 Current Status

- ✅ AI integration complete
- ✅ Supports both Gemini and OpenAI
- ✅ Graceful degradation implemented
- ✅ Context-aware responses
- ✅ Natural language time parsing
- ✅ Personalized coaching messages

**Your skill uses AI to make interactions more natural and engaging!**

