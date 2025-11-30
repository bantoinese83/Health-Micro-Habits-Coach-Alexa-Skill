#!/bin/bash

# Lint and format Python code with Ruff

set -e

echo "🔍 Running Ruff linter..."

# Activate virtual environment if available
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Check if ruff is installed
if ! command -v ruff &> /dev/null; then
    echo "❌ Ruff is not installed. Install it with: pip install ruff"
    exit 1
fi

# Run linting
echo "📋 Checking code quality..."
ruff check lambda_function.py lambda/lambda_function.py

# Run formatting check
echo "🎨 Checking code formatting..."
ruff format --check lambda_function.py lambda/lambda_function.py

echo "✅ All checks passed!"

