# Enterprise AI Copilot

# Enterprise AI Support Copilot

A Python-based customer support ticket management application.

## Features

- Customer ticket creation
- Automatic ticket classification
- Ticket priority detection
- Unique ticket IDs
- UTC ticket creation timestamps
- JSON-based ticket storage
- Retrieve tickets by ID
- Count tickets by category
- Automated tests using pytest

## Technology Stack

- Python 3.13
- JSON
- pytest
- Git and GitHub

## Project Structure

```text
enterprise-ai-copilot/
├── app/
│   ├── __init__.py
│   ├── classifier.py
│   ├── ticket_service.py
│   └── storage.py
├── data/
├── tests/
│   └── test_classifier.py
├── main.py
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd enterprise-ai-copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install pytest
```

### 5. Run the application

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

## Future Improvements

- FastAPI backend
- PostgreSQL database
- LLM-based ticket classification
- Retrieval-Augmented Generation (RAG)
- Enterprise integrations
- AI evaluation and monitoring

## Author

Aluguri Sri Valli
