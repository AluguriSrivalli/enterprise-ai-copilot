# FastAPI — Building HTTP APIs

## What FastAPI is
FastAPI is a Python framework for HTTP APIs. It uses Python type hints and Pydantic to validate request data and serialize responses.

## Run the project API
```powershell
uvicorn api:app --reload
```
`api` is `api.py`; `app` is the FastAPI instance in that module; `--reload` restarts the development server when code changes.

## Useful local URLs
- API: `http://127.0.0.1:8000`
- Health: `http://127.0.0.1:8000/health`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## HTTP methods
| Method | Typical purpose |
|---|---|
| GET | Retrieve |
| POST | Create |
| PUT | Replace |
| PATCH | Partially update |
| DELETE | Remove |

## Path and query parameters
```python
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    ...

@app.get("/tickets")
def list_tickets(skip: int = 0, limit: int = 10):
    ...
```
Example query URL: `/tickets?skip=0&limit=10`.

## Pydantic schemas
```python
from pydantic import BaseModel

class TicketCreate(BaseModel):
    customer_name: str
    description: str
```
Pydantic validates incoming data against the declared schema. Response schemas control the shape of returned data. With SQLAlchemy objects, `ConfigDict(from_attributes=True)` allows attribute-based serialization.

## Dependencies
FastAPI dependencies provide shared resources:
```python
def endpoint(db: Session = Depends(get_db)):
    ...
```
A database dependency can create a session, yield it to the route, and close it afterward.

## Authentication
The project protects ticket endpoints using an API key. The client must send the expected header. Store the key in `COPILOT_API_KEY` or the configured environment variable. Never commit or share the actual key. A health endpoint may intentionally be public for monitoring.

## Common status codes
| Code | Meaning |
|---:|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Validation Error |
| 500 | Internal Server Error |

## Troubleshooting
- **ASGI app import error:** check project root, filename `api.py`, object name `app`, and earlier import traceback.
- **Port in use:** `uvicorn api:app --reload --port 8001`.
- **401:** verify header name and environment variable presence without revealing the key.
- **422:** inspect response body for missing or invalid fields.
- **DB connection failure:** check URL, credentials, host, port, database health, and whether API runs on host or in Compose.

## Good practices
Keep routes focused; move business logic into service modules; validate input; return meaningful status codes; use dependencies for shared resources; test success and failure paths.
