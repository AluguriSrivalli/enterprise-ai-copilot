# Enterprise AI Copilot — Learning Notes

A reference library for the tools used in this project. Each concept has its own Markdown file with explanations, commands, examples, troubleshooting, and good practices.

## Contents
1. [Python fundamentals](01-python.md)
2. [Virtual environments and pip](02-python-environments.md)
3. [Git and GitHub](03-git-github.md)
4. [pytest](04-pytest.md)
5. [FastAPI](05-fastapi.md)
6. [Docker](06-docker.md)
7. [Docker Compose](07-docker-compose.md)
8. [PostgreSQL and psql](08-postgresql-psql.md)
9. [SQL fundamentals](09-sql.md)
10. [Indexes and EXPLAIN](10-indexes-explain.md)
11. [SQLAlchemy](11-sqlalchemy.md)
12. [Troubleshooting checklist](12-troubleshooting.md)

## Project context
- Windows 11 / PowerShell
- Python 3.13 in `.venv`
- FastAPI application
- PostgreSQL 16 through Docker Compose
- Compose database service: `db`
- Development database: `copilot_db`
- Test database: `copilot_test_db`

Always verify current configuration before relying on these values. Never put real secrets in notes or Git.

## Lesson log
| Lesson | Topics | Status |
|---|---|---|
| Days 1–3 | Python, modules, JSON, pytest basics | Covered |
| Day 4 | pytest fixtures, logging, HTTP, FastAPI health | Covered |
| Day 5 | FastAPI CRUD, Pydantic, API tests | Covered |
| Day 6 | API-key auth, pagination, filtering | Covered |
| Day 7 | Dockerfile and containerizing FastAPI | Covered |
| Day 8 | Docker Compose and PostgreSQL | Covered |
| Day 9 | SQLAlchemy integration | Covered |
| Day 10 | PostgreSQL integration tests | Covered |
| Day 11 | SQL, CRUD, aggregates, JOINs, indexes, EXPLAIN | In progress |

## Add future lessons
For each new topic, document: what it is, why it matters, core terminology, commands, project examples, troubleshooting, safety notes, and a short practice task.
