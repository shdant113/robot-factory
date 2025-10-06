# Overview
This is a Python script to execute a script that determines where a package should be placed based on its dimensions and mass.

## Prerequisites
- Python 3.7 or higher
- `pip` (Python package manager)
- `pytest` (for running tests)

## Execution
1. Clone the repository.
2. Create a virtual environment.
```bash
python -m venv venv
source venv/bin/activate
```
3. Run the script in a Python shell.
```bash
python
from scripts.get_package_stack import get_package_stack
result = get_package_stack(10, 10, 10, 10)
print(result)
```

Alternatively, use the Make command:
```bash
make script width=10 height=10 length=10 mass=10
```

## Testing
Using `pytest`: 
```bash
pytest tests/
```

Alternatively, use the Make command:
```bash
make test
```
