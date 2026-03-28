# Quickstart Guide: LeetCode Agent LangGraph

**Feature**: 001-github-ready-refactor
**Date**: 2026-03-29

## Prerequisites

Before starting, ensure you have:

1. **Python 3.10+** installed
   ```bash
   python --version  # Should show 3.10 or higher
   ```

2. **Ollama** installed and running with a model
   ```bash
   # Install Ollama (https://ollama.ai)
   # Pull the default model
   ollama pull qwen3:4b
   
   # Verify it's running
   ollama list
   ```

3. **LeetCode Account** with valid session credentials

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/leetcodeAgent-LangGraph.git
cd leetcodeAgent-LangGraph
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` with your credentials:
   ```bash
   # Required: Get these from your browser's LeetCode cookies
   LEETCODE_SESSION=your_session_token_here
   LEETCODE_CSRFTOKEN=your_csrf_token_here
   
   # Optional: Customize behavior
   LEETCODE_MAX_ATTEMPTS=3
   LEETCODE_LANGUAGE=cpp
   ```

### How to Get LeetCode Credentials

1. Log in to [leetcode.com](https://leetcode.com)
2. Open browser Developer Tools (F12)
3. Go to Application → Cookies → leetcode.com
4. Copy values for:
   - `LEETCODE_SESSION`
   - `csrftoken` → use as `LEETCODE_CSRFTOKEN`

## Usage

### Solve a Problem

```bash
python main.py "https://leetcode.com/problems/two-sum/"
```

### Expected Output

```text
Fetched problem: two-sum
Analyzing problem...
Planning strategy...
Generating code (attempt 1/3)...
Running tests...
Tests passed!
Submitting solution...
Status: submitted
Attempts: 1
Accepted: True
```

## Verification Checklist

After setup, verify everything works:

- [ ] `python --version` shows 3.10+
- [ ] `ollama list` shows qwen3:4b (or your chosen model)
- [ ] `.env` file exists with your credentials
- [ ] `python main.py "https://leetcode.com/problems/two-sum/"` runs without credential errors

## Troubleshooting

### "LEETCODE_SESSION environment variable is required"

Your `.env` file is missing or credentials are not set. Verify:
```bash
cat .env  # Should show LEETCODE_SESSION=...
```

### "Failed to connect to Ollama"

Ensure Ollama is running:
```bash
ollama serve  # Start Ollama server
```

### "Invalid LeetCode problem URL"

Use the full URL format:
```
https://leetcode.com/problems/problem-name/
```

### Tests fail repeatedly

- Check if the problem requires premium access
- Verify your LeetCode session hasn't expired
- Try a simpler problem like "two-sum"

## Next Steps

- Read the [Architecture Overview](../README.md#architecture) to understand the codebase
- See [Contributing Guide](../CONTRIBUTING.md) to contribute improvements
- Check [Extending LLM Providers](../README.md#extending-llm-providers) to use different models