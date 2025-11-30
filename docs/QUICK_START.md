# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Setup Environment
```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure AWS
- Create S3 bucket: `alexa-habit-coach-data`
- Create IAM role: `alexa-habit-coach-lambda-role`
- See: `docs/CONSOLE_SETUP.md` for details

### 3. Deploy Lambda
- Create function via AWS Console
- Upload: `deployment/lambda-deployment.zip`
- Handler: `lambda_function.lambda_handler`
- See: `docs/CONSOLE_QUICK_START.md`

### 4. Configure Alexa Skill
- Set endpoint to Lambda ARN
- Upload interaction model from `skill-package/`

### 5. Test
- Test in Alexa Developer Console
- Or use: `python tests/test_lambda.py`

## 📚 Documentation

- **Setup:** `docs/CONSOLE_SETUP.md`
- **Testing:** `docs/TESTING.md`
- **AI Features:** `docs/AI_SETUP.md`
- **Deployment:** `docs/CONSOLE_QUICK_START.md`

## 🛠️ Development

```bash
# Lint code
ruff check .

# Format code
ruff format .

# Run tests
python tests/test_lambda.py
```

## 📦 Project Structure

See `PROJECT_STRUCTURE.md` for complete structure.

