# Python Fundamentals

## What Python does in this project
Python implements ticket classification, application logic, the FastAPI service, database access, and tests. Python source files use `.py`.

## Running Python
```powershell
python --version
python
python main.py
python -m pytest
where.exe python
py -0p
```
`python -m ...` runs a module using the selected interpreter. `where.exe python` lists Python executables found on PATH; `py -0p` lists Python installations discovered by the Windows launcher.

## Core types
```python
name = "Ravi"                    # str
count = 3                        # int
score = 4.5                      # float
is_open = True                   # bool
categories = ["Billing", "Tech"] # list
ticket = {"id": 1, "priority": "High"}  # dict
```
- `str`: text; `int`: whole number; `float`: decimal; `bool`: True/False.
- `list`: ordered collection; `dict`: key-value mapping.
- Check a value with `type(value)`.

## Conditions and loops
```python
if priority == "High":
    print("Escalate")
elif priority == "Medium":
    print("Review")
else:
    print("Normal queue")

for category in categories:
    print(category)
```
Indentation is syntax in Python. Use consistent four-space indentation.

## Functions and type hints
```python
def classify_priority(description: str) -> str:
    if "urgent" in description.lower():
        return "High"
    return "Medium"
```
`def` defines a function; parameters are inputs; `return` sends a result back. Type hints document expected types but are not comprehensive runtime enforcement by themselves.

## Modules and packages
A module is usually a `.py` file. A package is a directory of related modules, commonly containing `__init__.py`.
```python
from app.classifier import classify_ticket
from app.database import get_db
```
Run project commands from the repository root so imports resolve as expected.

## Exceptions
```python
try:
    ticket_id = int("123")
except ValueError:
    print("Ticket ID must be numeric")
```
Handle expected exceptions explicitly. Avoid silently swallowing errors with broad exception handlers.

## JSON
```python
import json
data = {"customer": "Ravi", "priority": "High"}
text = json.dumps(data, indent=2)
restored = json.loads(text)
```
- `dumps`: Python object → JSON string.
- `loads`: JSON string → Python object.
- `dump`: write JSON to a file.
- `load`: read JSON from a file.

## Troubleshooting
**ModuleNotFoundError:** check the active interpreter, install the dependency into that environment, and run from the project root.

**Wrong Python version:** check `python --version`, `where.exe python`, and use `py -3.13` when creating the project environment.

**Code changes not visible:** save the file and verify you are editing the file actually being executed; restart the process if it does not reload.

## Good practices
Use descriptive names, focused functions, type hints where useful, explicit error handling, tests for business logic, and never hardcode secrets.
