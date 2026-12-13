# TextLens — CLI Text Analyzer

A lightweight Python command-line tool for basic text statistics and reading-quality insights. Built as a UCS 745 Cloud & DevOps lab project.

## Features

| Command | What it returns |
| --- | --- |
| `words` | Number of words |
| `chars` | Number of characters, including spaces |
| `sentences` | Number of sentences separated by `. `, `!` or `?` |
| `topword` | Most frequent word (case-insensitive) |
| `readtime` | Estimated reading time in minutes at 200 words per minute |
| `vowels` | Number of English vowels (`a, e, i, o, u`) |
| `longest` | Longest word found in the text |

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run it

Clone the repository and run commands from its root:

```bash
git clone https://github.com/madhavgaba2005/UCS745-TextLens-Git-Merge-Conflict.git
cd UCS745-TextLens-Git-Merge-Conflict

python textlens.py words "Git makes teamwork easy"
python textlens.py sentences "Hello world. This is TextLens!"
python textlens.py topword "git push git pull"
python textlens.py readtime "A short paragraph to estimate reading time."
python textlens.py vowels "DevOps"
python textlens.py longest "Python makes scripting productive"
```

The command-line format is:

```bash
python textlens.py <command> "<text>"
```

## Run the tests

The project uses Python's built-in `unittest` framework:

```bash
python -m unittest -v
```

The test suite covers all seven analysis commands and the unknown-command error path. A GitHub Actions workflow runs the tests on pushes and pull requests.

## Project structure

```text
.
├── textlens.py       # Analysis functions and CLI dispatcher
├── test_textlens.py  # Unit tests
└── .github/
    └── workflows/
        └── tests.yml # Automated test workflow
```

## Implementation notes

- The CLI accepts one command and one quoted text argument.
- `chars` includes whitespace; the underlying function also supports excluding whitespace when called from Python.
- `readtime` uses a fixed default speed of 200 words per minute.
- Empty input to `topword` or `longest` raises a `ValueError`.
- This is a small educational CLI project, not a production-grade natural-language processing tool.

## Author

**Madhav Gaba** · [GitHub](https://github.com/madhavgaba2005)
