# Project Structure

```
alexa-habit/
├── README.md                 # Main project documentation
├── requirements.txt          # Production dependencies
├── requirements-dev.txt      # Development dependencies
├── pyproject.toml           # Ruff configuration
├── pyrightconfig.json       # Type checking configuration
├── ask-resources.json       # ASK CLI configuration
├── .gitignore              # Git ignore rules
├── .env.example            # Environment variables template
│
├── lambda_function.py       # Main skill code (development)
├── ai_service.py           # AI service module (development)
│
├── lambda/                 # Lambda deployment code
│   ├── lambda_function.py  # Lambda handler
│   └── ai_service.py       # AI service for Lambda
│
├── skill-package/          # Alexa skill package
│   ├── skill.json         # Skill manifest
│   └── interactionModels/ # Interaction models
│       └── custom/
│           └── en-US.json
│
├── docs/                   # Documentation
│   ├── README.md          # Documentation index
│   ├── QUICK_SETUP.md     # Quick setup guide
│   ├── CONSOLE_SETUP.md   # AWS Console setup
│   ├── AWS_SETUP_GUIDE.md # Complete AWS guide
│   ├── AI_SETUP.md        # AI integration setup
│   ├── TESTING.md         # Testing guide
│   └── ...                # Other documentation
│
├── scripts/                # Utility scripts
│   ├── deploy_lambda.sh   # Lambda deployment
│   ├── setup_s3.sh        # S3 bucket setup
│   ├── lint.sh            # Linting script
│   └── ...                # Other scripts
│
├── tests/                  # Test files
│   ├── test_lambda.py     # Lambda function tests
│   ├── test_s3_complete.py # S3 integration tests
│   ├── check_access.py    # Access verification
│   └── ...                # Other tests
│
├── deployment/             # Deployment artifacts
│   ├── lambda-deployment.zip # Lambda package
│   ├── iam-policy.json    # IAM policy template
│   └── lambda-dev-policy.json # Lambda dev policy
│
└── venv/                  # Virtual environment (gitignored)
```

## Directory Descriptions

### Root Files
- **README.md** - Main project documentation
- **requirements.txt** - Production Python dependencies
- **requirements-dev.txt** - Development dependencies (Ruff, etc.)
- **pyproject.toml** - Ruff linting/formatting configuration
- **pyrightconfig.json** - Type checking configuration
- **ask-resources.json** - ASK CLI configuration for deployment
- **.gitignore** - Git ignore patterns
- **.env.example** - Environment variables template

### Source Code
- **lambda_function.py** - Main Alexa skill code (development version)
- **ai_service.py** - AI service module (development version)
- **lambda/** - Lambda deployment code (copied to this directory for packaging)

### Skill Package
- **skill-package/** - Alexa skill manifest and interaction models
  - **skill.json** - Skill metadata
  - **interactionModels/** - Voice interaction definitions

### Documentation
- **docs/** - All project documentation
  - Setup guides, deployment instructions, feature docs

### Scripts
- **scripts/** - Utility shell scripts
  - Deployment, setup, linting scripts

### Tests
- **tests/** - Test files and verification scripts

### Deployment
- **deployment/** - Deployment artifacts and templates
  - Lambda packages, IAM policies

## Key Files

### Main Code
- `lambda_function.py` - Core Alexa skill logic
- `ai_service.py` - AI integration (Gemini/OpenAI)

### Configuration
- `requirements.txt` - Dependencies
- `pyproject.toml` - Code quality config
- `ask-resources.json` - ASK CLI config

### Documentation
- `README.md` - Start here
- `docs/` - All documentation

## Development Workflow

1. **Edit code:** `lambda_function.py`, `ai_service.py`
2. **Test locally:** `python tests/test_lambda.py`
3. **Lint:** `ruff check .`
4. **Deploy:** Copy to `lambda/` and package
5. **Deploy to Lambda:** Use `scripts/deploy_lambda.sh` or console

## Deployment Workflow

1. Update code in root
2. Copy to `lambda/` directory
3. Package: `scripts/deploy_lambda.sh`
4. Upload `deployment/lambda-deployment.zip` to Lambda
5. Test in Alexa Developer Console

