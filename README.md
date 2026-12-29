
# OpenDev Tools

An open-source toolkit for developers, built with Python.

## Features

### 1. GitHub Repository Analyzer
- Retrieves repository information using the GitHub API.
- Displays stars, forks, open issues and programming language.
- Shows the repository URL and description.

### 2. Python Code Checker
- Checks Python syntax.
- Reports syntax errors and their line numbers.
- Supports individual `.py` files.

### 3. Security Scanner
- Scans supported project files for suspicious hardcoded secrets.
- Detects some API keys, tokens and passwords.
- Does not display detected secret values.

**Note:** The Security Scanner is a basic pattern-based checker.
It does not replace a professional security audit.

## Requirements

- Python 3.10 or newer
- pip
- Internet connection for GitHub Repository Analyzer

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/OpenDev-Tools.git
cd OpenDev-Tools
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python src/main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project Structure

```text
OpenDev-Tools/
├── src/
│   ├── main.py
│   ├── github_analyzer.py
│   ├── code_checker.py
│   └── security_scanner.py
├── tests/
│   ├── test_code_checker.py
│   ├── test_github_analyzer.py
│   └── test_security_scanner.py
├── docs/
├── examples/
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## Contributing

Contributions, bug reports and feature suggestions are welcome.

1. Fork this repository.
2. Create a feature branch.
3. Make your changes.
4. Add or update tests.
5. Submit a Pull Request.

## License

This project is licensed under the MIT License.
See the `LICENSE` file for details.
