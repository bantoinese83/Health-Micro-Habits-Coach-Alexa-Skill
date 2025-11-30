# Health Micro-Habits Coach PRD

## Overview

Health Micro-Habits Coach is an Alexa skill that prompts users for simple daily health habits (stretch, drink water, eye breaks) at customizable times and tracks streaks with motivational voice feedback. Targets busy professionals needing hands-free habit building. MVP focuses on core onboarding, reminders via proactive events, completion tracking, and progress reporting using ASK SDK v2 Python with S3 persistence.

## Target Users

- Full-stack developers and SaaS builders (5-8 hours screen time daily)
- Remote workers prone to sedentary habits
- Users familiar with voice interfaces, seeking 1-2 minute interactions
- Primary personas: "Alex the Developer" (codes 10hr/day, needs eye/stretch breaks); "Sam the Founder" (multitasks, forgets water intake)

## Key Features

### Core MVP Features

| Feature | Description | Priority |
|---------|-------------|----------|
| Onboarding Flow | Guided setup: select habit → set time → confirm. Supports 3 habits max. | P0 |
| Habit Completion | "Alexa, I did my stretch" → updates streak, gives feedback ("3 days!"). | P0 |
| Streak Reporting | "Check streaks" → reads active habits + streaks ("Stretch: 5 days ✅"). | P0 |
| Data Persistence | S3 storage per user ID for habits, streaks, last_done timestamps. | P0 |

### Post-MVP Enhancements

- Proactive reminders via Alexa Routines + skill events
- Multi-day streak reset logic (if missed >24hr)
- Email/Slack summaries ("Your weekly streaks")
- Habit customization (add "walk", set frequency)

## User Flows

### Onboarding (First Launch)

1. Launch: "Welcome! Say 'start setup'."
2. "Which habit? Stretch, water, or eyes."
3. "What time? Say '2 PM'." → Parses → Saves.
4. "Stretch set for 14:00. Add another?"

### Daily Usage

- Reminder trigger: "Time for your stretch! Say 'done' when finished."
- Completion: "Stretch done! 4-day streak 🔥."
- Check: "Stretch: 4 ✅, Water: 2 ⏳. Total: 12 days."

## Technical Requirements

- **Backend**: AWS Lambda (Python 3.9+), ASK SDK v2, boto3, S3Adapter
- **Storage**: S3 bucket `alexa-habit-coach-data` (users/{user_id}.json)
- **Interaction Model**:
  ```
  Intents: OnboardingStart, HabitSelect (slot:habit), SetHabitTime (slot:time), CompleteHabit (slot:habit), CheckStreaks
  Slots: habit{stretch,water,eyes}, time{AMAZON.TIME}
  ```
- **Permissions**: None (user_id-based, no account linking for MVP)
- **Proactive Events**: Skill endpoint receives REMINDER.FIRED for routine triggers

## VUI Design Principles

- **Concise responses**: <15 seconds, natural language ("Great job!").
- **Guided prompts**: Always offer 2-3 next actions.
- **Error recovery**: "Say stretch, water, or eyes" on mismatch.
- **Confirmation**: Echo time/habit before save.
- **Feedback tiers**: 1-day "Starting strong!", 5+ "Crushing it!"

## Success Metrics

- 30-day retention: 40% users complete ≥3 habits/week
- Session length: <2min average
- Certification pass: 100% on first submission
- User rating: ≥4.2 stars (focus on motivation + simplicity)

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Time parsing fails | Fallback to defaults + reprompt; add dateutil.parser |
| S3 permissions | Pre-create bucket, Lambda role with PutObject |
| Certification rejection | Follow WWA guidelines, test all intents |
| Low engagement | Streak gamification + email summaries |

## Launch Checklist

1. Deploy Lambda + S3 bucket
2. Build/publish Interaction Model in ASK Console
3. Test simulator: full onboarding → complete → check
4. Submit for certification (no purchases, simple custom skill)
5. Monitor CloudWatch logs for errors

This PRD supports rapid MVP build (1-2 days) with clear extension path to full habit platform.

