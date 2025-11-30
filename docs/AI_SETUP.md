# AI Integration Setup Guide

The Alexa Habit Coach skill now supports AI-powered enhancements using either **Google Gemini** or **OpenAI**.

## Features Enabled by AI

1. **Enhanced Feedback Messages**: More natural, personalized responses
2. **Better Time Parsing**: Understands complex time expressions like "after lunch", "mid afternoon"
3. **Personalized Coaching**: Context-aware motivational messages
4. **Natural Language Understanding**: Better interpretation of user intent

## Setup Instructions

### Option 1: Google Gemini (Recommended - Free Tier Available)

1. **Get API Key**:
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy the API key

2. **Install Latest SDK**:
   ```bash
   pip install -U google-genai
   ```

3. **Set Environment Variable**:
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```

4. **For AWS Lambda**:
   - Go to Lambda function → Configuration → Environment variables
   - Add: `GEMINI_API_KEY` = `your-api-key-here`
   - Add: `AI_PROVIDER` = `gemini` (optional, defaults to gemini)

### Option 2: OpenAI

1. **Get API Key**:
   - Go to [OpenAI Platform](https://platform.openai.com/api-keys)
   - Sign in and create an API key
   - Copy the API key

2. **Set Environment Variable**:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

3. **For AWS Lambda**:
   - Go to Lambda function → Configuration → Environment variables
   - Add: `OPENAI_API_KEY` = `your-api-key-here`
   - Add: `AI_PROVIDER` = `openai`

## Installation

The AI libraries are already in `requirements.txt`. Install them:

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
# For Gemini (latest SDK)
pip install -U google-genai

# For OpenAI (latest SDK)
pip install -U openai
```

**Note**: The code supports both the new `google-genai` SDK and the legacy `google-generativeai` SDK for backward compatibility.

## How It Works

### Graceful Degradation

The skill works **perfectly fine without AI**. If AI is unavailable:
- Falls back to rule-based responses
- Uses predefined feedback messages
- Standard time parsing still works
- No errors or failures

### When AI Enhances

AI is used to enhance:
- **Feedback messages**: Makes them more natural and personalized
- **Time parsing**: Handles complex expressions like "after my meeting"
- **Coaching messages**: Provides context-aware encouragement
- **Milestone celebrations**: More personalized milestone messages

### Example Enhancements

**Without AI:**
- "Stretch done! Awesome! That's 5 days in a row."

**With AI:**
- "Stretch done! You're building an incredible habit - 5 days strong! Keep that momentum going!"

**Time Parsing:**
- Without AI: "after lunch" → might fail or use default
- With AI: "after lunch" → "13:30" (understands context)

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Google Gemini API key | Yes (if using Gemini) |
| `OPENAI_API_KEY` | OpenAI API key | Yes (if using OpenAI) |
| `AI_PROVIDER` | `gemini` or `openai` | No (defaults to `gemini`) |

### Lambda Configuration

1. **Memory**: Increase to 512 MB (AI models need more memory)
2. **Timeout**: Increase to 10 seconds (AI calls can take 2-3 seconds)
3. **Environment Variables**: Add API keys as shown above

## Cost Considerations

### Google Gemini
- **Free Tier**: 60 requests/minute
- **Paid**: Very affordable, pay-per-use
- **Best for**: Most use cases, good free tier

### OpenAI
- **GPT-3.5-turbo**: ~$0.002 per 1K tokens
- **Typical cost**: ~$0.01-0.05 per 1000 interactions
- **Best for**: More advanced use cases

## Testing

### Test Without AI
```bash
# Don't set API keys - skill works normally
python -c "from lambda_function import *; print('✓ Works without AI')"
```

### Test With AI
```bash
export GEMINI_API_KEY="your-key"
python -c "from ai_service import get_ai_service; ai = get_ai_service(); print('✓ AI enabled' if ai and ai.enabled else '✗ AI disabled')"
```

## Troubleshooting

### AI Not Working

1. **Check API Key**: Ensure it's set correctly
2. **Check Logs**: Look for "AI service initialized" message
3. **Check Network**: Lambda needs internet access for API calls
4. **Check Quotas**: Ensure you haven't exceeded API limits

### Fallback Behavior

If AI fails for any reason:
- Skill continues normally
- Uses rule-based responses
- No user-facing errors
- Logs warnings for debugging

## Security Best Practices

1. **Never commit API keys** to version control
2. **Use AWS Secrets Manager** for production (recommended)
3. **Rotate keys regularly**
4. **Monitor usage** to detect anomalies
5. **Set up API key restrictions** in provider dashboard

## Advanced: Using AWS Secrets Manager

For production, store API keys in AWS Secrets Manager:

```python
import boto3
import json

def get_secret(secret_name: str) -> dict:
    client = boto3.client('secretsmanager')
    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response['SecretString'])

# In ai_service.py, modify __init__:
secret = get_secret('alexa-habit-ai-keys')
gemini_key = secret.get('GEMINI_API_KEY')
```

## Monitoring

Monitor AI usage:
- **Lambda CloudWatch Logs**: Check for AI-related errors
- **API Dashboard**: Monitor usage in Gemini/OpenAI dashboards
- **Cost Tracking**: Set up billing alerts

## Disabling AI

To disable AI completely:
1. Remove API keys from environment variables
2. Skill will automatically fall back to rule-based responses
3. No code changes needed

