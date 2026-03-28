# Contributing to LeetCode Agent LangGraph

Thank you for your interest in contributing to the LeetCode Agent! This document provides guidelines and instructions for contributing to the project.

## 🚀 Quick Start

### Development Environment Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/leetcode-agent-LangGraph.git
   cd leetcode-agent-LangGraph
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Development Dependencies**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your LeetCode credentials (see README.md)
   ```

5. **Verify Setup**
   ```bash
   # Run tests
   pytest

   # Check code quality
   ruff check .
   mypy .
   ```

## 📋 Development Workflow

### Branch Strategy

- **Main branch**: `main` - stable, production-ready code
- **Feature branches**: `feature/description` - new features or enhancements
- **Bug fixes**: `fix/description` - bug fixes and patches
- **Documentation**: `docs/description` - documentation improvements

### Making Changes

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Your Changes**
   - Follow the code style guidelines below
   - Add tests for new functionality
   - Update documentation as needed

3. **Test Your Changes**
   ```bash
   # Run full test suite
   pytest -v

   # Check code quality
   ruff check .
   ruff format .
   mypy .
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

5. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   # Create Pull Request on GitHub
   ```

## 🎨 Code Style Guidelines

### Python Code Standards

This project follows the [LeetCode Agent Constitution](/.specify/memory/constitution.md) and modern Python best practices:

#### 1. Code Formatting
- **Tool**: `ruff` (replaces black, isort, flake8)
- **Line length**: 100 characters
- **Target**: Python 3.10+

#### 2. Type Hints
- **Required**: All public functions must have type hints
- **Tool**: `mypy` with strict mode
- **Example**:
  ```python
  def solve_problem(problem_url: str) -> Dict[str, Any]:
      """Solve a LeetCode problem."""
      pass
  ```

#### 3. Documentation
- **Module docstrings**: Required for all modules
- **Function docstrings**: Required for all public functions
- **Format**: Google-style docstrings
- **Example**:
  ```python
  def fetch_problem(url: str) -> Tuple[str, str]:
      """
      Fetch problem content from LeetCode.
      
      Args:
          url: Full LeetCode problem URL
          
      Returns:
          Tuple of (problem_content, problem_slug)
          
      Raises:
          ValueError: If URL format is invalid
      """
  ```

#### 4. Error Handling
- **Principle**: Fail fast with clear error messages
- **Pattern**: Use specific exception types
- **Logging**: Use structured logging, not print statements
- **Example**:
  ```python
  try:
      result = api_call()
  except requests.RequestException as e:
      logger.error(f"API call failed: {e}")
      raise RuntimeError(f"Failed to fetch data: {e}") from e
  ```

### LangGraph-Specific Guidelines

#### 1. Agent Architecture
- **Inheritance**: All agents must inherit from `BaseAgent`
- **Interface**: Consistent method signatures across agents
- **Testing**: Each agent must be independently testable
- **Example**:
  ```python
  class ProblemAnalystAgent(BaseAgent):
      def analyze(self, description: str) -> ProblemDescription:
          """Analyze problem and extract key information."""
          pass
  ```

#### 2. Node Functions
- **Signature**: `(state: LeetCodeState) -> LeetCodeState`
- **Immutability**: Return new state dict, never mutate input
- **Logging**: Log state transitions at INFO level
- **Example**:
  ```python
  def analyze_problem(state: LeetCodeState) -> LeetCodeState:
      logger.info("Starting problem analysis")
      # ... processing ...
      return {
          **state,
          "analysis": result,
          "status": "analyzed"
      }
  ```

#### 3. State Management
- **Types**: Use TypedDict or Pydantic models
- **Validation**: Validate state transitions
- **Serialization**: Ensure state is JSON-serializable

## 🧪 Testing Guidelines

### Test Structure

```
tests/
├── conftest.py          # Shared fixtures
├── unit/                # Unit tests
│   ├── test_agents.py   # Agent logic tests
│   ├── test_nodes.py    # Node function tests
│   └── test_state.py    # State validation tests
└── integration/         # Integration tests
    └── test_graph_flow.py  # End-to-end workflow tests
```

### Writing Tests

#### 1. Unit Tests
- **Scope**: Test individual functions/classes in isolation
- **Mocking**: Mock external dependencies (LLM calls, API requests)
- **Example**:
  ```python
  def test_problem_analyst_extracts_constraints(mock_llm):
      agent = ProblemAnalystAgent()
      result = agent.analyze("Given an array...")
      assert result.constraints is not None
  ```

#### 2. Integration Tests
- **Scope**: Test component interactions
- **Mocking**: Mock external APIs, use real LangGraph execution
- **Example**:
  ```python
  def test_graph_handles_retry_logic(mock_leetcode_api):
      graph = create_leetcode_graph()
      # Test retry behavior when API calls fail
  ```

#### 3. Test Fixtures
- **Location**: `tests/conftest.py`
- **Purpose**: Shared test data and mocked dependencies
- **Example**:
  ```python
  @pytest.fixture
  def sample_problem_state():
      return {
          "problem_slug": "two-sum",
          "description": "Given an array...",
          # ... other fields
      }
  ```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_agents.py

# Run with coverage
pytest --cov=. --cov-report=html

# Run integration tests only
pytest -m integration
```

## 📝 Documentation Standards

### README Updates
- Update feature lists when adding new capabilities
- Add examples for new CLI options or configuration
- Update architecture diagrams if workflow changes

### Code Documentation
- **Docstrings**: Required for all public APIs
- **Comments**: Explain "why", not "what"
- **Type hints**: Document complex types and return values

### Changelog
- Follow [Keep a Changelog](https://keepachangelog.com/) format
- Document breaking changes clearly
- Include migration instructions for major changes

## 🔍 Pull Request Guidelines

### PR Checklist

Before submitting a pull request, ensure:

- [ ] **Tests**: All tests pass (`pytest`)
- [ ] **Linting**: Code passes all checks (`ruff check .`)
- [ ] **Formatting**: Code is properly formatted (`ruff format .`)
- [ ] **Types**: Type checking passes (`mypy .`)
- [ ] **Documentation**: Updated for any new features
- [ ] **Constitution**: Changes follow project constitution
- [ ] **Backwards compatibility**: No breaking changes without discussion

### PR Description Template

```markdown
## Description
Brief description of changes and motivation.

## Type of Change
- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing completed

## Constitution Compliance
- [ ] Follows modular agent architecture
- [ ] Maintains clear node/flow design
- [ ] Uses proper state management
- [ ] Includes error handling
- [ ] Has appropriate documentation
- [ ] Meets production readiness standards
```

### Review Process

1. **Automated Checks**: All CI checks must pass
2. **Code Review**: At least one maintainer review required
3. **Testing**: Verify changes work as expected
4. **Constitution Check**: Ensure compliance with project standards
5. **Merge**: Squash merge with descriptive commit message

## 🐛 Bug Reports

### Before Reporting
1. Check existing issues for duplicates
2. Test with the latest version
3. Verify configuration is correct

### Bug Report Template
```markdown
**Bug Description**
Clear description of the bug.

**Steps to Reproduce**
1. Step one
2. Step two
3. See error

**Expected Behavior**
What should happen.

**Environment**
- Python version:
- Operating system:
- LLM model:
- Configuration (without secrets):

**Logs**
Include relevant log output (remove any sensitive information).
```

## 💡 Feature Requests

### Before Requesting
1. Check if feature already exists or is planned
2. Consider if it fits the project scope
3. Think about implementation complexity

### Feature Request Template
```markdown
**Feature Description**
Clear description of the proposed feature.

**Use Case**
Why is this feature needed? What problem does it solve?

**Proposed Solution**
How should this feature work?

**Alternatives Considered**
Other approaches you've considered.

**Additional Context**
Any other relevant information.
```

## 🏗️ Architecture Contributions

### Adding New Agents
1. Inherit from `BaseAgent`
2. Implement required interface methods
3. Add comprehensive tests
4. Update documentation
5. Follow naming convention: `{Purpose}Agent`

### Adding New LLM Providers
1. Follow extension points in README
2. Maintain `BaseAgent` interface compatibility
3. Add provider-specific configuration
4. Include setup documentation
5. Add integration tests

### Modifying Graph Structure
1. Discuss changes in an issue first
2. Ensure backwards compatibility
3. Update architecture diagrams
4. Add migration guide if needed

## 📞 Getting Help

- **Issues**: Create a GitHub issue for bugs or questions
- **Discussions**: Use GitHub Discussions for general questions
- **Documentation**: Check README and code documentation first

## 🎯 Good First Issues

Look for issues labeled `good first issue` or `help wanted`. These are typically:
- Documentation improvements
- Small bug fixes
- Test additions
- Code cleanup tasks

Thank you for contributing to LeetCode Agent LangGraph! 🚀