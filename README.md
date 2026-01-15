# 🧠 GitHub Repository Explainer Agent

An intelligent AI-powered agent that analyzes GitHub repositories and provides comprehensive explanations at multiple difficulty levels. Built with LangGraph and Streamlit, this tool helps developers understand repository structure, architecture, and code flow.

## Features

- **Repository Analysis**: Automatically fetches and parses GitHub repositories
- **Multi-Level Explanations**: Provides beginner, intermediate, and advanced level explanations
- **Architecture Analysis**: Breaks down repository structure and design patterns
- **Flow Analysis**: Analyzes code execution flow and dependencies
- **Execution Stories**: Explains how the code executes step-by-step
- **Structured Output**: Generates organized, easy-to-read explanations
- **Web UI**: User-friendly Streamlit interface for interactive analysis

## Project Structure

```
ai_bot/
├── app/
│   ├── agents/
│   │   └── repo_explainer.py      # Main LangGraph workflow agent
│   ├── nodes/
│   │   ├── repoFetcher.py         # Fetches GitHub repo content
│   │   ├── repoParser.py          # Parses repository structure
│   │   ├── arcitechtureAnalyzer.py # Analyzes architecture patterns
│   │   ├── flowAnalyzer.py        # Analyzes code execution flow
│   │   ├── explainer.py           # High-level explanation generation
│   │   ├── structureExplainer.py  # Explains repository structure
│   │   ├── executionExplainer.py  # Explains code execution
│   │   └── output.py              # Formats final output
│   ├── states/
│   │   └── repo_agent_state.py    # Agent state definitions
│   ├── prompts/
│   │   ├── repo_prompt.py         # Repository analysis prompts
│   │   ├── reviewer_prompts.py    # Code review prompts
│   │   └── teacher_prompts.py     # Educational prompts
│   ├── tools/                     # Helper utilities
│   ├── utils/                     # Common utilities
│   ├── run_agent.py               # CLI entry point
│   └── ui.py                      # Streamlit web interface
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ai_bot
```

2. **Create a Python virtual environment** (Python 3.10+)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
Create a `.env` file in the project root:
```env
GITHUB_TOKEN=your_github_token_here
GOOGLE_API_KEY=your_google_api_key_here  # For LangChain Google Generative AI
```

## Usage

### Web Interface (Recommended)

Run the Streamlit application:
```bash
streamlit run app/ui.py
```

Then open your browser to `http://localhost:8501` and:
1. Enter a GitHub repository URL
2. Select an explanation level (beginner, intermediate, advanced)
3. Click "Analyze Repository"
4. View the comprehensive explanation

### Command Line

Run the agent programmatically:
```bash
python app/run_agent.py
```

Edit the `initial_state` in `run_agent.py` to analyze different repositories:
```python
initial_state = {
    "input": {
        "repo_url": "https://github.com/pallets/flask",
        "branch": "main",
        "user_goal": "understand repo",
        "explanation_level": "beginner"  # or "intermediate", "advanced"
    }
}
```

## How It Works

The agent follows a multi-step LangGraph workflow:

1. **Repo Fetcher**: Clones and fetches the GitHub repository
2. **Repo Parser**: Extracts and parses the repository structure
3. **Architecture Analyzer**: Identifies design patterns and architecture
4. **Flow Analyzer**: Analyzes code execution and dependencies
5. **High-Level Explainer**: Generates a high-level overview
6. **Structural Explainer**: Explains the repository organization
7. **Execution Story**: Creates a step-by-step execution narrative
8. **Output Formatter**: Compiles and formats the final explanation

## Dependencies

- **LangGraph**: Agent orchestration framework
- **LangChain**: LLM framework and utilities
- **langchain-google-genai**: Google Generative AI integration
- **Streamlit**: Web UI framework
- **FastAPI/Uvicorn**: API server capabilities
- **FAISS**: Vector similarity search
- **PyPDF**: PDF processing
- **Pandas/NumPy**: Data processing

See `requirements.txt` for complete dependency list.

## Configuration

### Environment Variables
- `GITHUB_TOKEN`: GitHub API token for repository access
- `GOOGLE_API_KEY`: API key for Google Generative AI models

### Explanation Levels
- **Beginner**: Simple, accessible explanations with basic terminology
- **Intermediate**: Balanced explanations with technical details
- **Advanced**: In-depth analysis with advanced concepts and patterns

## Examples

### Example 1: Analyze Flask Repository
```python
initial_state = {
    "input": {
        "repo_url": "https://github.com/pallets/flask",
        "branch": "main",
        "user_goal": "understand repo",
        "explanation_level": "beginner"
    }
}
```

### Example 2: Analyze Django (Advanced)
```python
initial_state = {
    "input": {
        "repo_url": "https://github.com/django/django",
        "branch": "main",
        "user_goal": "understand repo",
        "explanation_level": "advanced"
    }
}
```

## Development

### Running Tests
```bash
pytest
```

### Project Metadata
- **Name**: git-bot
- **Version**: 0.1.0
- **Python**: >= 3.10
- **Description**: GitHub repository explainer bot and analysis bot

## Troubleshooting

### Connection Issues
- Ensure `GITHUB_TOKEN` is set correctly
- Check internet connectivity
- Verify the repository URL is valid and public

### API Key Issues
- Ensure `GOOGLE_API_KEY` is set in `.env`
- Check that your Google API quota hasn't been exceeded

### Large Repository Issues
- Some large repositories may take longer to analyze
- Consider analyzing specific branches or directories

## Future Enhancements

- [ ] Support for private repositories
- [ ] Caching mechanism for analyzed repositories
- [ ] Multi-language documentation generation
- [ ] Custom analysis templates
- [ ] Batch repository analysis
- [ ] API endpoint for programmatic access

## License

[Add your license here]

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## Author

[Add your name/organization here]

---

Built with ❤️ using LangGraph and Streamlit