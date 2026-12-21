## Run tests in Jenkins

Jenkins commands depend on the operating system of the agent running the job.

### Windows

1. Go to **Job → Configure → Build Steps → Execute Windows batch command**.
2. Add the following commands:

```bat
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
pytest tests
```

### Linux

1. Go to **Job → Configure → Build Steps → Execute shell**.
2. Add the following commands:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest tests
```

### What do these commands do?

- `python -m venv venv` / `python3 -m venv .venv` — creates a Python virtual environment.
- `activate.bat` / `source .venv/bin/activate` — activates the virtual environment.
- `pip install -r requirements.txt` — installs dependencies.
- `pytest tests` — runs automated tests from the `tests` directory.

**Important:** Do not use `|| true` after the Pytest command. It forces the shell to return a successful exit code even when tests fail. Without it, Jenkins can correctly detect failed tests and mark the build as failed.