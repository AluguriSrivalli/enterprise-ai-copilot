# Enterprise AI Copilot — Troubleshooting Checklist

## Python
```powershell
python --version
where.exe python
python -m pip --version
python -c "import sys; print(sys.executable)"
```
Confirm the intended `.venv` interpreter is active.

## Git
```powershell
git status
git diff
git diff --cached
```
Inspect staged changes. Confirm `.env`, credentials, `.venv`, caches, and generated files are not staged.

## Docker / Compose
```powershell
docker info
docker compose ps
docker compose logs db
docker compose logs api
docker compose config
```
If daemon unavailable, start Docker Desktop and wait for engine readiness. If a service exits, inspect logs before changing configuration.

## PostgreSQL
```powershell
docker compose exec db pg_isready -U copilot_user -d copilot_db
docker compose exec db psql -U copilot_user -d copilot_db
```
Inside psql:
```sql
\conninfo
SELECT current_database();
SELECT current_user;
```
Host-run Python needs a published PostgreSQL port. Containers use the Compose service hostname.

## API
```powershell
uvicorn api:app --reload
```
Check module/object names, imports, environment variables, port availability, and database connectivity. Open `/docs` to inspect routes and schemas.

## Tests
```powershell
python -m pytest -v
python -m pytest tests\test_api.py -v
```
Verify test database URL, existence, and fixture setup/teardown. Ensure tests cannot target development or production data.

## Windows host port checks
```powershell
Test-NetConnection localhost -Port 5432
Test-NetConnection localhost -Port 8000
```
A failed connection may mean no listener, missing port publishing, or a firewall/network issue. Check service state and port mapping.

## General diagnostic method
1. Capture the complete error.
2. Identify the process that produced it: PowerShell, Python, Docker, API, or PostgreSQL.
3. Check current directory and active environment.
4. Check service state and logs.
5. Verify host vs container network context.
6. Inspect configuration with secrets redacted.
7. Change one thing at a time.
8. Rerun the smallest relevant check.
9. Record the root cause and fix in the appropriate concept note.
