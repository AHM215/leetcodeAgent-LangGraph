# LeetCode Agent LangGraph

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

A LangGraph-based agent that automatically solves LeetCode problems using local Large Language Models (LLMs). The agent analyzes problems, selects appropriate algorithmic strategies, generates code solutions, and submits them to LeetCode.

## ✨ Features

- **🤖 Automated Problem Solving**: End-to-end workflow from problem analysis to code submission
- **🧠 Multi-Stage Reasoning**: Separate agents for analysis, strategy planning, and code generation
- **🔄 Retry Logic**: Resilient API interactions with exponential backoff
- **🔒 Secure Configuration**: Environment-based credential management (no hardcoded secrets)
- **📊 State Management**: Full workflow state tracking and checkpointing
- **🎯 Local LLM Support**: Works with Ollama and other local model providers
- **🔧 Modular Architecture**: Clean separation of concerns following LangGraph best practices

## 🏗️ Architecture

```mermaid
graph TD
    A[Problem URL] --> B[Fetch Problem]
    B --> C[Analyze Problem]
    C --> D[Plan Strategy]
    D --> E[Generate Code]
    E --> F[Test Code]
    F --> G{Tests Pass?}
    G -->|Yes| H[Submit Solution]
    G -->|No| I{Max Attempts?}
    I -->|No| E
    I -->|Yes| J[Handle Failure]
    H --> K[Success]
    J --> L[Failed]
    
    style C fill:#e1f5fe
    style D fill:#f3e5f5
    style E fill:#e8f5e8
    style F fill:#fff3e0
```

The agent follows a structured workflow:

1. **Analysis Agent**: Extracts problem requirements, constraints, and examples
2. **Strategy Agent**: Selects optimal algorithmic approach based on problem characteristics
3. **Coding Agent**: Generates code implementation following the chosen strategy
4. **Testing Pipeline**: Runs test cases and handles retry logic for failed attempts
5. **Submission**: Submits successful solutions to LeetCode

## 📋 Prerequisites

- **Python 3.10+**: Required for modern type hints and language features
- **Ollama**: Local LLM runtime for code generation
  - Install from [ollama.ai](https://ollama.ai)
  - Pull a supported model: `ollama pull qwen3:4b`
- **LeetCode Account**: Valid session credentials for API access

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/leetcode-agent-LangGraph.git
cd leetcode-agent-LangGraph
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy the example environment file and add your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your LeetCode credentials:

```bash
# Required: Get these from your browser after logging into leetcode.com
LEETCODE_SESSION=your_session_token_here
LEETCODE_CSRFTOKEN=your_csrf_token_here

# Optional: Customize behavior (defaults provided)
# MAX_ATTEMPTS=3
# DEFAULT_LANGUAGE=cpp
# MODEL_NAME=ollama/qwen3:4b
```

### 5. Get LeetCode Credentials

1. Log in to [leetcode.com](https://leetcode.com) in your browser
2. Open Developer Tools (F12)
3. Go to **Application** → **Cookies** → **leetcode.com**
4. Copy the values for:
   - `LEETCODE_SESSION` → use as `LEETCODE_SESSION`
   - `csrftoken` → use as `LEETCODE_CSRFTOKEN`

## 📖 Usage

### Basic Usage

Solve a LeetCode problem by providing its URL:

```bash
python main.py "https://leetcode.com/problems/two-sum/"
```

### Expected Output

```
INFO - LeetCode Agent starting...
INFO - Configuration validation passed
INFO - Starting to solve problem: https://leetcode.com/problems/two-sum/
INFO - Fetching problem data...
INFO - Problem slug: two-sum
INFO - Generating code template...
INFO - Starting graph execution...
INFO - Workflow completed - Status: submitted, Attempts: 2
INFO - Submission result - Accepted: True
INFO - Problem solved successfully!
```

### Supported Programming Languages

The agent supports all LeetCode programming languages:
- `cpp` (default), `java`, `python`, `python3`, `c`, `csharp`
- `javascript`, `typescript`, `php`, `swift`, `kotlin`, `dart`
- `golang`, `ruby`, `scala`, `rust`, `racket`, `erlang`, `elixir`

Change the default language via environment variable:
```bash
DEFAULT_LANGUAGE=python python main.py "https://leetcode.com/problems/two-sum/"
```

## 🔌 Extending LLM Providers

The agent currently supports Ollama as the LLM provider, with clear extension points for adding other providers in the future.

### Current Architecture

The LLM integration is centralized in the `BaseAgent` class:

```python
# agents/base_agent.py
from langchain_ollama import ChatOllama

class BaseAgent:
    def __init__(self, model_name: str = "qwen3"):
        self.model = ChatOllama(
            model="qwen3:4b",
            temperature=0.1,
        )
```

### Adding New Providers

To add support for other LLM providers (OpenAI, Anthropic, etc.), follow this pattern:

1. **Update BaseAgent**: Add provider selection logic
   ```python
   def _create_llm(self, provider: str, model_name: str):
       if provider == "ollama":
           return ChatOllama(model=model_name)
       elif provider == "openai":
           return ChatOpenAI(model=model_name)
       # Add more providers here
   ```

2. **Update Configuration**: Add provider settings
   ```python
   # config/settings.py
   llm_provider: str = Field(default="ollama")
   openai_api_key: Optional[str] = None
   ```

3. **Update Environment**: Add new variables to `.env.example`
   ```bash
   # LLM Provider Configuration
   LLM_PROVIDER=ollama  # ollama, openai, anthropic
   OPENAI_API_KEY=your_key_here  # if using OpenAI
   ```

### Extension Points

Key areas designed for extension:

- **`agents/base_agent.py`**: LLM provider abstraction
- **`config/settings.py`**: Provider-specific configuration
- **`config/llm_config.py`**: Model parameter management
- **Individual agent classes**: Provider-specific prompt optimization

### Contribution Guidelines

When adding new providers:
1. Maintain the existing `BaseAgent` interface
2. Add comprehensive error handling and validation
3. Include provider-specific documentation
4. Add tests for the new provider integration
5. Update this README with setup instructions

## 🧪 Development

### Running Tests

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html
```

### Code Quality

The project uses modern Python tooling for code quality:

```bash
# Linting and formatting
ruff check .          # Check for issues
ruff format .         # Format code

# Type checking
mypy .               # Static type analysis
```

### Project Structure

```
├── agents/           # LLM agent implementations
├── config/           # Configuration and settings
├── edges/            # LangGraph conditional edges
├── graphs/           # Workflow definitions
├── integrations/     # External API clients
├── nodes/            # LangGraph node functions
├── prompts/          # LLM prompt templates
├── state/            # State management
├── tests/            # Test suite
└── main.py          # CLI entry point
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:

- Setting up the development environment
- Code style and standards
- Testing requirements
- Pull request process

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) for the workflow orchestration framework
- [Ollama](https://ollama.ai) for local LLM runtime
- [LeetCode](https://leetcode.com) for providing the problem-solving platform

---

**⚠️ Disclaimer**: This tool is for educational purposes. Please respect LeetCode's terms of service and use responsibly.