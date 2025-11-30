# Health Micro-Habits Coach - Alexa Skill

An intelligent Alexa skill that helps users build and maintain healthy micro-habits (stretching, hydration, eye breaks) with AI-enhanced personalized feedback, streak tracking, and smart reminders.

## ✨ Features

- **Three Core Habits**: Stretching, Water intake, Eye breaks
- **Smart Streak Tracking**: Automatic streak management with best streak records
- **AI-Enhanced Feedback**: Personalized responses using Google Gemini or OpenAI
- **Time-Based Reminders**: Customizable reminder times with natural language parsing
- **Progress Insights**: Detailed progress reports with milestones and achievements
- **Contextual Coaching**: Time-aware suggestions and personalized greetings

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- AWS Account with Lambda, S3, and IAM access
- Alexa Developer Account
- (Optional) Google Gemini API key or OpenAI API key for AI features

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/bantoinese83/Health-Micro-Habits-Coach-Alexa-Skill.git
   cd Health-Micro-Habits-Coach-Alexa-Skill
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional, for AI features)
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

## 📦 Deployment

### AWS Setup

1. **Create S3 Bucket**
   - Bucket name: `alexa-habit-coach-data`
   - Region: `us-east-2` (or your preferred region)
   - Create via AWS Console or CLI

2. **Create IAM Role for Lambda**
   - Role name: `alexa-habit-coach-lambda-role`
   - Attach policies:
     - `AWSLambdaBasicExecutionRole` (for CloudWatch logs)
     - Custom policy with S3 permissions (see `deployment/iam-policy.json`)

3. **Create Lambda Function**
   - Runtime: Python 3.11
   - Handler: `lambda_function.lambda_handler`
   - Role: `alexa-habit-coach-lambda-role`
   - Upload code (zip file with dependencies)

4. **Configure Environment Variables** (in Lambda Console)
   - `GEMINI_API_KEY`: Your Google Gemini API key (optional)
   - `OPENAI_API_KEY`: Your OpenAI API key (optional)
   - `AI_PROVIDER`: `gemini` or `openai` (default: `gemini`)

### Alexa Skill Setup

1. **Create Skill in Developer Console**
   - Go to: https://developer.amazon.com/alexa/console/ask
   - Create new skill: "Health Micro-Habits Coach"
   - Invocation name: `health micro habits coach`

2. **Configure Endpoint**
   - Endpoint type: AWS Lambda ARN
   - ARN: Your Lambda function ARN
   - Region: Match your Lambda region

3. **Upload Interaction Model**
   - Go to Build tab
   - Upload `skill-package/interactionModels/custom/en-US.json`
   - Click "Build Model"

4. **Test**
   - Go to Test tab
   - Enable testing for your skill
   - Try: "open health micro habits coach"

## 🧪 Testing

### Local Testing

Test the Lambda function locally:
```bash
python tests/deployment/test_ai_complete.py
```

### Lambda Testing

Use the test events in `tests/deployment/`:
1. Lambda Console → Test tab
2. Create test events from JSON files
3. Run tests in sequence (Select → Set Time → Complete)

### Manual JSON Testing

In Alexa Developer Console Test tab:
1. Use "Manual JSON" tab
2. Copy JSON from `tests/deployment/test_manual_json.json`
3. Test various intents

## 🤖 AI Integration

### Setup AI (Optional)

The skill works perfectly without AI, but AI enhances responses with personalized feedback.

**Google Gemini (Recommended - Free Tier)**
1. Get API key: https://makersuite.google.com/app/apikey
2. Add to Lambda environment: `GEMINI_API_KEY=your-key`
3. Set provider: `AI_PROVIDER=gemini`

**OpenAI**
1. Get API key: https://platform.openai.com/api-keys
2. Add to Lambda environment: `OPENAI_API_KEY=your-key`
3. Set provider: `AI_PROVIDER=openai`

### AI Features

- **Enhanced Feedback**: More personalized completion messages
- **Natural Time Parsing**: Understands "after lunch", "mid afternoon"
- **Milestone Celebrations**: Unique messages for achievements
- **Streak Recovery**: Encouraging messages when getting back on track

See `docs/AI_USAGE_GUIDE.md` for details.

## 📁 Project Structure

```
.
├── lambda_function.py          # Main Lambda handler
├── ai_service.py               # AI integration (Gemini/OpenAI)
├── requirements.txt             # Python dependencies
├── skill-package/              # Alexa skill package
│   └── interactionModels/      # Interaction model JSON
├── tests/                      # Test files
│   └── deployment/             # Lambda test events
├── docs/                       # Documentation
│   ├── AI_USAGE_GUIDE.md       # AI integration guide
│   └── debug/                  # Debugging guides
└── deployment/                  # Deployment configs
    └── iam-policy.json         # IAM policy template
```

## 🎯 Usage Examples

**Start Setup**
- "Open health micro habits coach"
- "Start setup"

**Select Habit**
- "I want stretch"
- "Let's do water"
- "Set up eyes"

**Set Time**
- "At 9 AM"
- "After lunch"
- "Evening"

**Complete Habit**
- "I did my stretch"
- "Stretch done"
- "I finished my water"

**Check Progress**
- "Check my streaks"
- "How am I doing"
- "What's my progress"

## 🔧 Configuration

### Environment Variables

- `GEMINI_API_KEY`: Google Gemini API key (optional)
- `OPENAI_API_KEY`: OpenAI API key (optional)
- `AI_PROVIDER`: `gemini` or `openai` (default: `gemini`)

### Constants (in `lambda_function.py`)

- `DEFAULT_BUCKET`: S3 bucket name (default: `alexa-habit-coach-data`)
- `DEFAULT_TIME`: Default reminder time (default: `09:00`)
- `STREAK_RESET_HOURS`: Hours before streak resets (default: `48`)

## 🐛 Troubleshooting

### Common Issues

**"No Content" in Alexa Simulator**
- Ensure interaction model is built (Build tab → Build Model)
- Check Lambda function has Alexa trigger permission
- Verify endpoint ARN is correct

**S3 Access Denied**
- Verify Lambda role has S3 permissions
- Check bucket name matches configuration
- Ensure `s3:PutObject`, `s3:GetObject`, `s3:ListBucket` permissions

**AI Not Working**
- Check API keys are set in Lambda environment
- Verify `google-genai` or `openai` package is in deployment
- Check CloudWatch logs for AI initialization messages

See `docs/debug/` for detailed troubleshooting guides.

## 📚 Documentation

- **AI Integration**: `docs/AI_USAGE_GUIDE.md`
- **Deployment**: `docs/LAMBDA_DEPLOY.md`
- **Testing**: `docs/TESTING.md`
- **Troubleshooting**: `docs/debug/`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [Alexa Skills Kit SDK for Python](https://github.com/alexa/alexa-skills-kit-sdk-for-python)
- AI powered by Google Gemini and OpenAI
- AWS Lambda for serverless execution

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check documentation in `docs/`
- Review CloudWatch logs for errors

---

**Happy Habit Building! 🎯**
