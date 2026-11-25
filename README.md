# Personality-Based Job Matcher

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.8%2B-blue)

Rule-based job recommendations based on an MBTI personality type.

## Features

- Maps an MBTI type to a short list of suggested job roles
- Case-insensitive input (`"infj"` and `"INFJ"` both work)
- Falls back to a gentle default suggestion for unrecognized types
- Pure Python — no external dependencies or model downloads
- Ships with example mappings for `INTJ`, `ENFP`, `ISTP`, and `INFJ`

## Requirements

- Python 3.6 or newer
- Standard library only (no third-party packages)

## Installation

```bash
pip install -r requirements.txt
```

No third-party dependencies are needed, so this step is only required if you add your own to `requirements.txt`.

## Usage

The repository contains a single source module that defines `suggest_jobs`. Import it (here as `matcher`) and call it with an MBTI type:

```python
from matcher import suggest_jobs

print(suggest_jobs("INFJ"))
# ['Counselor', 'Teacher']

print(suggest_jobs("infj"))
# ['Counselor', 'Teacher']

print(suggest_jobs("XXXX"))
# ['Research more about yourself']
```

> **Note:** The recommendations are illustrative and rule-based. The built-in table only covers a few MBTI types; extend the `MBTI_JOBS` mapping to add more.

## Project Structure

```text
Job-Matching-via-Personality/
├── Job Matching via Personality.py   # suggest_jobs and MBTI_JOBS mapping
├── requirements.txt
└── README.md
```

## License

This project is released under the **MIT License**.

## Author

**Roxana Khaleghi**
