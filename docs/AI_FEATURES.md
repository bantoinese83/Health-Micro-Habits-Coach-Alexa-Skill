# AI Integration Features

## 🚀 What's New

Your Alexa Habit Coach skill now supports **AI-powered enhancements** using either **Google Gemini** or **OpenAI**!

## ✨ AI-Enhanced Features

### 1. **Natural Language Feedback**
- **Before**: "Stretch done! Awesome! That's 5 days in a row."
- **With AI**: "Stretch done! You're building an incredible habit - 5 days strong! Keep that momentum going!"

### 2. **Smart Time Parsing**
- Understands complex expressions:
  - "after lunch" → "13:30"
  - "mid afternoon" → "15:00"
  - "around dinner time" → "18:00"
  - "after my meeting" → Context-aware parsing

### 3. **Personalized Coaching Messages**
- **Streak Recovery**: Encouraging messages when users get back on track
- **Milestone Celebrations**: Unique, personalized messages for achievements
- **Low Activity**: Gentle nudges when users haven't been active

### 4. **Context-Aware Responses**
- AI considers:
  - Current streak lengths
  - Total completions
  - Active habits
  - User's progress history
- Generates responses tailored to individual progress

## 🎯 How It Works

### Graceful Degradation
- **Works perfectly without AI** - all features function normally
- **Falls back automatically** if AI is unavailable
- **No errors or failures** - seamless experience

### When AI Enhances
1. **Feedback Messages**: AI makes responses more natural and personal
2. **Time Parsing**: Handles complex time expressions
3. **Coaching**: Provides context-aware encouragement
4. **Milestones**: Personalized celebration messages

## 📋 Quick Setup

### Google Gemini (Recommended - Free Tier)

```bash
# 1. Get API key from https://makersuite.google.com/app/apikey
# 2. Set environment variable
export GEMINI_API_KEY="your-key-here"

# 3. For AWS Lambda, add to Environment Variables:
# GEMINI_API_KEY = your-key-here
# AI_PROVIDER = gemini (optional)
```

### OpenAI

```bash
# 1. Get API key from https://platform.openai.com/api-keys
# 2. Set environment variable
export OPENAI_API_KEY="your-key-here"

# 3. For AWS Lambda, add to Environment Variables:
# OPENAI_API_KEY = your-key-here
# AI_PROVIDER = openai
```

## 💡 Example Interactions

### Enhanced Completion Response
**User**: "I did my stretch"

**Without AI**:
- "Stretch done! Awesome! That's 5 days in a row."

**With AI**:
- "Stretch done! You're building an incredible habit - 5 days strong! Keep that momentum going!"

### Smart Time Parsing
**User**: "Set reminders for after lunch"

**Without AI**:
- Might use default time or fail

**With AI**:
- Understands "after lunch" → Sets to "13:30"

### Milestone Celebration
**User**: Completes 7th day

**Without AI**:
- "🎉 Milestone alert! You've reached 7 days!"

**With AI**:
- "🎉 Incredible! 7 days of consistency - you're building a real habit! This is just the beginning of your journey!"

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `GEMINI_API_KEY` | Google Gemini API key | `AIza...` |
| `OPENAI_API_KEY` | OpenAI API key | `sk-...` |
| `AI_PROVIDER` | Provider choice | `gemini` or `openai` |

### Lambda Settings
- **Memory**: 512 MB (recommended)
- **Timeout**: 10 seconds (AI calls take 2-3 seconds)
- **Environment Variables**: Add API keys

## 💰 Cost Considerations

### Google Gemini
- ✅ **Free Tier**: 60 requests/minute
- ✅ Very affordable pay-per-use
- ✅ Best for most use cases

### OpenAI
- 💵 GPT-3.5-turbo: ~$0.002 per 1K tokens
- 💵 Typical: ~$0.01-0.05 per 1000 interactions
- 💵 Best for advanced use cases

## 🛡️ Security

1. **Never commit API keys** to version control
2. **Use AWS Secrets Manager** for production
3. **Rotate keys regularly**
4. **Monitor usage** in provider dashboards
5. **Set API key restrictions**

## 📊 Monitoring

- **CloudWatch Logs**: Check for "AI service initialized"
- **API Dashboards**: Monitor usage in Gemini/OpenAI
- **Billing Alerts**: Set up cost monitoring

## 🔄 Disabling AI

To disable AI:
1. Remove API keys from environment variables
2. Skill automatically uses rule-based responses
3. No code changes needed

## 🎓 Technical Details

### Architecture
- **Optional Import**: AI service is imported conditionally
- **Fallback Logic**: Every AI call has a fallback
- **Error Handling**: AI failures don't break the skill
- **Performance**: AI calls are async-friendly

### Code Structure
```
ai_service.py          # AI service module
lambda_function.py     # Main skill with AI integration
```

### Integration Points
1. `get_streak_feedback()` - Enhanced with AI
2. `parse_time()` - AI-powered time parsing
3. `CompleteHabitIntentHandler` - AI coaching messages
4. Milestone celebrations - AI-enhanced messages

## 📚 See Also

- `AI_SETUP.md` - Detailed setup instructions
- `SMART_FEATURES.md` - Other smart features
- `README.md` - General project documentation

