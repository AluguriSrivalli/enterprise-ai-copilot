# SQLAlchemy

## What SQLAlchemy is
SQLAlchemy is a Python library for relational databases. It provides SQL execution tools and an ORM (Object Relational Mapper) that maps Python classes to database tables.

## Key concepts
- Engine: manages database connectivity and connection pooling.
- Database URL: specifies dialect, driver, host, database, and credentials.
- Declarative Base: base class for ORM models.
- Model: Python class mapped to a table.
- Session: unit of work for querying and changing ORM objects.
- Transaction: operations committed or rolled back together.

## Database URL
A psycopg URL has this general form:
```text
postgresql+psycopg://username:password@host:5432/database_name
```
The API container uses `db` as the host on the Compose network. Host-run tests use `localhost` when port 5432 is published. Keep real passwords in environment variables.

## Engine and session factory
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
```
Load `DATABASE_URL` from configuration rather than hardcoding credentials.

## Declarative model (SQLAlchemy 2.x style)
```python
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Ticket(Base):
    __tablename__ = "tickets"
    ticket_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_name: Mapped[str] = mapped_column(String(100))
```
The project may use another valid SQLAlchemy declaration style.

## Session lifecycle with FastAPI
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```
This creates a session for a request and closes it afterward. Closing a session does not mean pending changes are automatically committed; transaction behavior should be explicit.

## Basic ORM operations
```python
# Create
ticket = Ticket(customer_name="Ravi", ...)
db.add(ticket)
db.commit()
db.refresh(ticket)

# Read
ticket = db.query(Ticket).filter(Ticket.ticket_id == 1).first()

# Update
if ticket is not None:
    ticket.status = "Resolved"
    db.commit()

# Delete
if ticket is not None:
    db.delete(ticket)
    db.commit()
```
These are illustrative patterns; SQLAlchemy 2.x also supports the newer `select()` API.

## Transaction methods
- `commit()`: commits current transaction.
- `rollback()`: rolls back current transaction.
- `refresh(obj)`: reloads object attributes from database.
- `close()`: closes session and releases resources.

After a database exception, a session may require `rollback()` before it can be reused.

## create_all and migrations
```python
Base.metadata.create_all(bind=engine)
```
This creates missing tables from metadata; it is not a full schema migration system and does not reliably alter existing tables for every model change. Use a migration tool such as Alembic for controlled schema evolution.

## Troubleshooting
- **Connection refused:** check DB health, host vs container hostname, port mapping, URL.
- **Authentication failed:** verify username/password configuration without exposing secrets.
- **Relation does not exist:** check database, schema, table name, and whether migrations/table creation ran.
- **Session failed after exception:** rollback and inspect the original error.
- **Model change not reflected:** create_all is not a general migration tool.

## Good practices
Keep URLs and secrets out of source code. Use a clear session lifecycle. Commit intentionally; rollback failed transactions. Separate test and development databases. Use migrations for schema changes. Do not share a Session across concurrent requests.
