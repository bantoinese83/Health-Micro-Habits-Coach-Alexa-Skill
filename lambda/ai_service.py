"""
AI Service for Alexa Habit Coach

Supports both Google Gemini and OpenAI for enhanced natural language processing,
conversational responses, and intelligent habit coaching.
"""

import logging
import os
from typing import Any

logger = logging.getLogger(__name__)

# Try to import AI libraries (optional)
# Try new google-genai SDK first, fallback to old google-generativeai
GEMINI_AVAILABLE = False
GEMINI_NEW_SDK = False
google_genai = None
genai = None

try:
    from google import genai as google_genai_new

    GEMINI_AVAILABLE = True
    GEMINI_NEW_SDK = True
    google_genai = google_genai_new
except ImportError:
    try:
        import google.generativeai as genai_old

        GEMINI_AVAILABLE = True
        GEMINI_NEW_SDK = False
        genai = genai_old
    except ImportError:
        logger.info(
            "Google Gemini not available - install with: pip install google-genai"
        )

try:
    from openai import OpenAI

    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logger.info("OpenAI not available - install with: pip install openai")


class AIService:
    """AI service supporting both Gemini and OpenAI"""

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

    def generate_response(
        self,
        prompt: str,
        context: dict[str, Any] | None = None,
        max_tokens: int = 150,
    ) -> str | None:
        """
        Generate AI response

        Args:
            prompt: The prompt/question for AI
            context: Optional context about user's habits/progress
            max_tokens: Maximum response length

        Returns:
            AI-generated response or None if unavailable
        """
        if not self.enabled:
            return None

        try:
            # Build enhanced prompt with context
            enhanced_prompt = self._build_prompt(prompt, context)

            if self.provider == "gemini" and self.enabled:
                if self.use_new_gemini_sdk and self.gemini_client:
                    # New google-genai SDK
                    response = self.gemini_client.models.generate_content(
                        model="gemini-2.0-flash-exp",
                        contents=enhanced_prompt,
                    )
                    # Extract text from response - handle various response structures
                    if hasattr(response, "text"):
                        return response.text.strip()
                    elif hasattr(response, "candidates") and response.candidates:
                        candidate = response.candidates[0]
                        if hasattr(candidate, "content"):
                            if hasattr(candidate.content, "parts"):
                                return candidate.content.parts[0].text.strip()
                            elif hasattr(candidate.content, "text"):
                                return candidate.content.text.strip()
                    # Try direct attribute access
                    if hasattr(response, "content"):
                        content = response.content
                        if hasattr(content, "parts") and content.parts:
                            return content.parts[0].text.strip()
                    return None
                elif self.gemini_model:
                    # Old google-generativeai SDK
                    response = self.gemini_model.generate_content(
                        enhanced_prompt,
                        generation_config={
                            "temperature": 0.7,
                            "max_output_tokens": max_tokens,
                        },
                    )
                    return response.text.strip() if response.text else None

            elif self.provider == "openai" and self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o",  # Updated to latest model
                    messages=[
                        {
                            "role": "system",
                            "content": self._get_system_prompt(context),
                        },
                        {"role": "user", "content": prompt},
                    ],
                    max_tokens=max_tokens,
                    temperature=0.7,
                )
                return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error("AI generation error: %s", e)
            return None

        return None

    def _build_prompt(self, prompt: str, context: dict[str, Any] | None) -> str:
        """Build enhanced prompt with context"""
        if not context:
            return prompt

        context_str = self._format_context(context)
        return f"{context_str}\n\nUser: {prompt}\nAssistant:"

    def _get_system_prompt(self, context: dict[str, Any] | None) -> str:
        """Get system prompt for OpenAI"""
        base = (
            "You are a friendly, encouraging health and habit coach for an Alexa skill. "
            "Keep responses brief (under 20 seconds when spoken), natural, and motivating. "
            "Use casual, conversational language."
        )

        if context:
            context_str = self._format_context(context)
            return f"{base}\n\nUser Context:\n{context_str}"
        return base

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

    def enhance_feedback(
        self,
        base_feedback: str,
        streak: int,
        habit_name: str,
        user_data: Any,
    ) -> str:
        """
        Enhance feedback message with AI

        Args:
            base_feedback: Base feedback message
            streak: Current streak
            habit_name: Name of habit
            user_data: User data object

        Returns:
            Enhanced feedback or original if AI unavailable
        """
        if not self.enabled:
            return base_feedback

        try:
            context = {
                "habits": {
                    name: {
                        "enabled": data.enabled,
                        "streak": data.streak,
                        "completed_today": data.is_completed_today(),
                    }
                    for name, data in user_data.habits.items()
                },
                "total_days": user_data.total_days,
            }

            prompt = (
                f"User just completed their {habit_name} habit, reaching a {streak} day streak. "
                f"Give a brief, encouraging, natural response (under 15 words). "
                f"Base message: '{base_feedback}'. Make it more personal and motivating."
            )

            enhanced = self.generate_response(prompt, context, max_tokens=50)
            return enhanced if enhanced else base_feedback
        except Exception as e:
            logger.warning("Failed to enhance feedback with AI: %s", e)
            return base_feedback

    def parse_natural_time(self, time_input: str) -> str | None:
        """
        Use AI to parse natural language time expressions

        Args:
            time_input: Natural language time (e.g., "after lunch", "mid afternoon")

        Returns:
            Time in HH:MM format or None
        """
        if not self.enabled:
            return None

        try:
            prompt = (
                f"Convert this time expression to 24-hour format (HH:MM): '{time_input}'. "
                "Return ONLY the time in HH:MM format, nothing else. "
                "Examples: 'morning' -> '09:00', 'after lunch' -> '13:30', 'evening' -> '18:00'"
            )

            response = self.generate_response(prompt, max_tokens=10)
            if response:
                # Extract time from response
                time_str = response.strip().split()[0] if response.strip() else None
                if time_str and ":" in time_str:
                    return time_str
        except Exception as e:
            logger.warning("AI time parsing failed: %s", e)

        return None

    def generate_coaching_message(
        self,
        user_data: Any,
        situation: str,
    ) -> str | None:
        """
        Generate personalized coaching message

        Args:
            user_data: User data object
            situation: Situation description (e.g., "streak_broken", "milestone_reached")

        Returns:
            Coaching message or None
        """
        if not self.enabled:
            return None

        try:
            context = {
                "habits": {
                    name: {
                        "enabled": data.enabled,
                        "streak": data.streak,
                        "best_streak": data.best_streak,
                    }
                    for name, data in user_data.habits.items()
                },
                "total_days": user_data.total_days,
            }

            prompts = {
                "streak_broken": (
                    "User's habit streak was reset. Give a brief, encouraging message "
                    "(under 20 words) to help them get back on track without being preachy."
                ),
                "milestone_reached": (
                    "User reached a major milestone. Give a brief, celebratory message "
                    "(under 20 words) that's exciting but not over the top."
                ),
                "low_activity": (
                    "User hasn't been very active. Give a brief, gentle nudge "
                    "(under 20 words) to encourage them without pressure."
                ),
            }

            prompt = prompts.get(
                situation, "Give a brief, encouraging message (under 20 words)."
            )
            return self.generate_response(prompt, context, max_tokens=50)
        except Exception as e:
            logger.warning("Failed to generate coaching message: %s", e)
            return None


# Global AI service instance (optional)
ai_service: AIService | None = None


def get_ai_service() -> AIService | None:
    """Get or create AI service instance"""
    global ai_service
    if ai_service is None:
        provider = os.environ.get("AI_PROVIDER", "gemini").lower()
        ai_service = AIService(provider=provider)
    return ai_service if ai_service.enabled else None
