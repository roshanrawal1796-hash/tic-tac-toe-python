# Tic-Tac-Toe Game – Python

A two-player command-line Tic-Tac-Toe game built with Python and object-oriented programming. The repository includes automated tests and a GitHub Actions CI workflow.

## Features

- Two-player gameplay (X and O)
- 3×3 board with positions 1–9
- Row, column, and diagonal win detection
- Draw detection
- Invalid and occupied move handling
- Replay option
- Automated tests with pytest
- GitHub Actions runs tests on pushes, pull requests, and manual runs
- CI tests against Python 3.11 and 3.12

## Project structure

```text
tic-tac-toe-python/
├── .github/workflows/python-tests.yml
├── tests/test_game.py
├── game.py
├── main.py
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.11 or newer
- pip

## Run the game

```bash
python main.py
```

Enter a number from 1 to 9 to place your mark. Players take turns as X and O.

## Run automated tests

Install the development dependency:

```bash
python -m pip install -r requirements-dev.txt
```

Run tests:

```bash
python -m pytest -v
```

## GitHub Actions

The workflow is located at `.github/workflows/python-tests.yml`. It runs automatically on:

- `push`
- `pull_request`
- `workflow_dispatch` (manual run)

The workflow checks out the repository, sets up Python 3.11 and 3.12, installs pytest, and runs the test suite.

## Learning outcomes

This project demonstrates Python classes, methods, input validation, exception handling, unit testing, Git version control, YAML workflow configuration, CI triggers, jobs, steps, runners, and environment variables.
