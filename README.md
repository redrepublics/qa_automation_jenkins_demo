## Run tests in Jenkins

To run automated tests in Jenkins using a Python virtual environment:

1. Go to **Job → Configure → Build Steps → Execute Windows batch command**.
2. Add the following commands:

```bat
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
pytest
```

These commands will:
- Create a Python virtual environment.
- Activate the virtual environment.
- Install dependencies from `requirements.txt`.
- Run automated tests using Pytest.