# Python PEP8 - NewsAPI Extraction Project

A Python project demonstrating PEP8 compliance and best practices while extracting news articles from the NewsAPI service.

## Project Overview

This project is designed to:
- Extract news articles from [NewsAPI](https://newsapi.org/)
- Follow Python PEP8 style guidelines strictly
- Provide learning examples for intermediate and advanced Python concepts
- Demonstrate proper project structure and documentation practices

## Project Structure

```
python_pep8/
├── README.md                 # Project documentation
├── config.py                 # Configuration file (API keys and settings)
├── main.py                   # Main application entry point
├── requirements.txt          # Project dependencies
├── pyproject.toml            # Poetry configuration (if using Poetry)
├── src/                      # Source code directory
│   ├── __init__.py
│   ├── newsapi_client.py     # NewsAPI client implementation
│   ├── models.py             # Data models
│   └── utils.py              # Utility functions
└── examples/                 # Learning examples (intermediate/advanced Python)
    ├── context_managers.py   # Context manager examples
    ├── decorators.py         # Decorator patterns
    ├── async_patterns.py      # Asynchronous programming examples
    └── README.md             # Examples documentation
```

## Tools & Dependencies

### Core Dependencies

- **Python 3.8+** - Base programming language
- **requests** - HTTP library for API calls
- **python-dotenv** - Environment variable management

### Development & Documentation Tools

- **Astral Tools** (via `ruff` and `uv`)
  - `ruff` - Fast Python linter and formatter (PEP8 compliance)
  - `uv` - Ultra-fast Python package installer and resolver
  
- **Claude for Documentation** - AI-assisted code documentation and comments

- **TOML** (pyproject.toml) - Project configuration in TOML format for modern Python packaging

## Installation & Setup

### 1. Clone/Navigate to Project Directory

```bash
cd /Users/diegonaranjo/Documents/learning/Python/python_pep8
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

Using `uv` (Astral's package manager):
```bash
uv pip install -r requirements.txt
```

Or using traditional pip:
```bash
pip install -r requirements.txt
```

### 4. Get NewsAPI Key

1. Visit [NewsAPI.org](https://newsapi.org/)
2. Sign up for a free account
3. Copy your API key from the dashboard

### 5. Create `config.py` File

Create a new file named `config.py` in the project root:

```bash
touch config.py
```

Add the following template to `config.py`:

```python
# filepath: config.py
"""Project configuration file."""

# NewsAPI Configuration
NEWSAPI_KEY = "your_api_key_here"  # Get from https://newsapi.org/
NEWSAPI_BASE_URL = "https://newsapi.org/v2"
```

**⚠️ Important:** Replace `"your_api_key_here"` with your actual NewsAPI key.

### 6. (Optional) Use Environment Variables

For security, use `python-dotenv` instead of hardcoding keys:

Create a `.env` file in the project root:
```
NEWSAPI_KEY=your_api_key_here
```

## Usage

### Basic Example

```bash
python main.py
```

## PEP8 Compliance

This project uses `ruff` to ensure strict PEP8 compliance:

```bash
# Check for PEP8 violations
ruff check .

# Auto-format code to PEP8 standards
ruff format .
```

## Examples Folder

The `examples/` directory contains learning materials for:
- **Context managers** - Proper resource management
- **Decorators** - Function and class decoration patterns
- **Async patterns** - Asynchronous and concurrent programming

See `examples/README.md` for detailed documentation.

## Requirements File

The `requirements.txt` file contains all project dependencies:

```
requests>=2.28.0
python-dotenv>=0.19.0
ruff>=0.0.275
```

Install with:
```bash
pip install -r requirements.txt
```

## Configuration Summary

| Element | Purpose | Location |
|---------|---------|----------|
| **config.py** | Store API keys and settings | Project root |
| **requirements.txt** | List Python dependencies | Project root |
| **pyproject.toml** | Modern Python project config | Project root |
| **.env** | Environment variables (optional, safer) | Project root |
| **ruff** | Linter & formatter for PEP8 | dev dependency |

## Contributing

Ensure all code follows PEP8 guidelines:
```bash
ruff check . && ruff format .
```

## Resources

- [PEP8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [NewsAPI Documentation](https://newsapi.org/docs)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
---
## 📞 Connect with me:
<div>
  <p align="center">
  <a href="https://www.linkedin.com/in/diegonaranjo94/" target="blank">
    <img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/linked-in-alt.svg" alt="imorange" height="30" width="40" />
    </a>
  <a href="https://www.instagram.com/diegonaranjo.94/" target="blank">
    <img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/instagram.svg" alt="imorange" height="30" width="40" />
    </a>
  <a href="https://github.com/diegonaranjo94" target="blank">
    <img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/github.svg" alt="imorange" height="30" width="40" />
    </a>
  </p>
</div>