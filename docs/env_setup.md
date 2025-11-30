# Environment Variables Setup

## Do You Need `.env`?

**Short answer: No, but it's helpful for local development.**

### For AWS Lambda (Production)
❌ **No `.env` file needed**
- Environment variables are set in **Lambda Configuration**
- Go to: Lambda → Configuration → Environment variables
- Add your API keys there

### For Local Development/Testing
✅ **`.env` is helpful but optional**
- Makes testing easier
- Keeps API keys out of your shell history
- Requires `python-dotenv` package

## Setup Options

### Option 1: No `.env` (Current Setup)
**Works for:**
- AWS Lambda deployment
- Testing with shell environment variables

**Usage:**
```bash
export GEMINI_API_KEY="your-key"
export AI_PROVIDER="gemini"
python your_script.py
```

### Option 2: With `.env` (Recommended for Local Dev)
**Works for:**
- Local development
- Testing on your machine
- Keeping keys organized

**Setup:**
1. Install `python-dotenv`:
   ```bash
   pip install python-dotenv
   ```

2. Create `.env` file:
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

3. Load in code (optional - see below)

## Adding `.env` Support (Optional)

If you want to use `.env` for local development, add this to `ai_service.py`:

```python
import os
from typing import Any

# Optional: Load .env file for local development
try:
    from dotenv import load_dotenv
    load_dotenv()  # Loads .env file if it exists
except ImportError:
    pass  # python-dotenv not installed, skip

# Rest of your code...
```

**Note:** This is optional. The code works fine without it using `os.environ.get()`.

## Current Implementation

The code currently uses:
```python
gemini_key = os.environ.get("GEMINI_API_KEY")
openai_key = os.environ.get("OPENAI_API_KEY")
```

This works with:
- ✅ Shell environment variables
- ✅ AWS Lambda environment variables
- ✅ `.env` file (if you add `python-dotenv` and `load_dotenv()`)

## Recommendation

**For AWS Lambda:**
- Don't use `.env`
- Set environment variables in Lambda configuration

**For Local Development:**
- Use `.env` if you want convenience
- Or just use shell `export` commands

## Security Notes

1. ✅ `.env` is already in `.gitignore` (won't be committed)
2. ✅ Never commit API keys to git
3. ✅ Use AWS Secrets Manager for production (advanced)

