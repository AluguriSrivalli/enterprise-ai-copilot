# Python Virtual Environments and pip

## Why a virtual environment?
A virtual environment isolates one project's packages from other projects and global Python. This prevents dependency-version conflicts. The project environment is `.venv`.

## Create and activate (Windows PowerShell)
```powershell
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
The execution-policy setting applies only to the current PowerShell process. The prompt normally shows `(.venv)` when active.

Deactivate:
```powershell
deactivate
```

## Verify the interpreter
```powershell
python --version
where.exe python
python -m pip --version
python -c "import sys; print(sys.executable)"
```
The selected interpreter should point inside the project's `.venv`.

## Install packages
```powershell
python -m pip install --upgrade pip
python -m pip install fastapi
python -m pip install -r requirements.txt
python -m pip show fastapi
python -m pip freeze
```
Prefer `python -m pip` so pip runs under the selected interpreter.

## VS Code
Open the project folder → Command Palette → **Python: Select Interpreter** → choose `.venv`. Make sure the editor and integrated terminal use the same environment.

## Troubleshooting
- **Activation blocked:** run the process-scoped execution-policy command, then activate again.
- **Installed package cannot be imported:** check `sys.executable` and `python -m pip show package-name`; package may have been installed into another interpreter.
- **Multiple Python versions:** create the environment with `py -3.13 -m venv .venv`.
- **Dependency missing in Docker:** confirm it is in the dependency file copied and installed by the Dockerfile.

## Good practices
Do not commit `.venv/`. Declare dependencies in the project dependency file. Use the same interpreter for installing packages, running the API, and running tests.
