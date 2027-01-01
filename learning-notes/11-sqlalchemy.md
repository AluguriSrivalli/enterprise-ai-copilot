# SQLAlchemy Deep Dive

## Day 12 — SQLAlchemy ORM, Database Sessions, CRUD, Transactions and Query Optimization

## 1. What is SQLAlchemy?

SQLAlchemy is a Python SQL toolkit and Object Relational Mapper (ORM).

It allows Python applications to communicate with relational databases such as PostgreSQL.

Instead of writing SQL statements manually for every operation, we can use Python classes and objects to perform database operations.

Our Enterprise AI Copilot project uses SQLAlchemy to connect FastAPI with PostgreSQL.

### Why SQLAlchemy?

- Maps Python classes to database tables.
- Provides database connection management.
- Supports CRUD operations.
- Manages database sessions and transactions.
- Supports relationships between database tables.
- Helps write reusable and maintainable database code.

## 2. SQLAlchemy architecture

Our application follows this flow:

FastAPI endpoint → SQLAlchemy Session → SQLAlchemy Engine → PostgreSQL.

### Main components

**Engine**

Manages database connectivity and connection pooling.

**Session**

Manages database operations and transactions.

**Base**

Provides the foundation for declarative SQLAlchemy models.

**Model**

A Python class representing a database table.

**Database**

Stores the actual records in PostgreSQL.

## 3. Understanding app/database.py

Our implementation:

```python
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://copilot_user:local-dev-password@localhost:5432/copilot_db",
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 3.1 Importing dependencies

- `os`: accesses environment variables.
- `create_engine`: creates the SQLAlchemy engine.
- `declarative_base`: creates the base class for ORM models.
- `sessionmaker`: creates a database session factory.

### 3.2 Database URL

```python
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://copilot_user:local-dev-password@localhost:5432/copilot_db",
)
```

`os.getenv()` checks whether the environment variable exists.

If it exists, that value is used. Otherwise, the default connection URL is used.

Connection URL structure:

```text
postgresql+psycopg://username:password@host:port/database_name
```

Components:

- `postgresql`: database type.
- `psycopg`: PostgreSQL Python driver.
- `copilot_user`: database username.
- Password: database authentication password.
- `localhost`: database host for local Python execution.
- `5432`: PostgreSQL port.
- `copilot_db`: database name.

### 3.3 Why Docker uses a different host

When the API runs inside Docker Compose, `localhost` refers to the API container itself.

The database is accessed through the Compose service name:

```text
postgresql+psycopg://copilot_user:<password>@db:5432/copilot_db
```

Here, `db` is the PostgreSQL service name.

Docker Compose provides internal networking so the API container can resolve the database service.

### 3.4 Creating the engine

```python
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)
```

The engine manages database connectivity and connection pooling.

`pool_pre_ping=True` checks whether a pooled connection is still alive before using it.

Creating an engine does not necessarily open a database connection immediately. Connections are generally established when needed.

### 3.5 Creating sessions

```python
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)
```

`sessionmaker` creates a factory for SQLAlchemy sessions.

Whenever we call:

```python
db = SessionLocal()
```

a new session is created.

Important configuration:

- `bind=engine`: associates sessions with our engine.
- `autocommit=False`: transactions must be explicitly committed.
- `autoflush=False`: pending changes are not automatically flushed before every query.

A flush sends pending changes to the database within the current transaction. It does not commit the transaction.

### 3.6 Creating Base

```python
Base = declarative_base()
```

All our SQLAlchemy declarative models inherit from Base.

Example:

```python
class Ticket(Base):
    __tablename__ = "tickets"
```

SQLAlchemy registers model metadata so it can understand the corresponding database table.

### 3.7 Understanding get_db()

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

Execution:

1. Creates a database session.
2. Yields the session to the FastAPI endpoint.
3. Allows the endpoint to perform database operations.
4. Executes the finally block after the dependency is finished.
5. Closes the session and releases its resources.

This is a resource-management pattern used with FastAPI dependency injection.

Closing a session is not the same as committing a transaction.

## 4. Understanding app/models.py

Our implementation:

```python
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer, String, Text

from app.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(50), nullable=False)
    priority = Column(String(20), nullable=False)
    status = Column(String(20), nullable=False, default="Open")
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
```

### 4.1 Model definition

```python
class Ticket(Base):
    __tablename__ = "tickets"
```

- `Ticket` is our Python ORM model.
- It inherits from `Base`.
- `__tablename__` maps it to the PostgreSQL table named `tickets`.

### 4.2 Column definitions

| Column | SQLAlchemy type | Purpose |
|---|---|---|
| ticket_id | Integer | Unique ticket identifier |
| customer_name | String(100) | Customer name |
| description | Text | Ticket description |
| category | String(50) | Ticket category |
| priority | String(20) | Ticket priority |
| status | String(20) | Ticket status |
| created_at | DateTime | Creation timestamp |

### 4.3 Primary key

```python
ticket_id = Column(Integer, primary_key=True, index=True)
```

- `Integer`: integer data type.
- `primary_key=True`: uniquely identifies each row.
- `index=True`: requests an index on the column.

Primary keys are indexed by PostgreSQL automatically in the form of a unique index. Explicit `index=True` is generally redundant for a primary-key column.

### 4.4 Nullable

```python
customer_name = Column(String(100), nullable=False)
```

`nullable=False` means the database does not allow NULL values in this column.

### 4.5 Default value

```python
status = Column(String(20), nullable=False, default="Open")
```

If a new ORM object does not specify a status, SQLAlchemy applies the default value when inserting the record.

### 4.6 Timezone-aware timestamp

```python
created_at = Column(
    DateTime(timezone=True),
    nullable=False,
    default=lambda: datetime.now(timezone.utc),
)
```

- `DateTime(timezone=True)`: represents a timezone-aware database datetime.
- `datetime.now(timezone.utc)`: generates the current UTC time.
- `lambda`: delays evaluation until the default is needed.

This ensures new records receive their own creation timestamp.

## 5. SQLAlchemy and FastAPI dependency injection

Example endpoint pattern:

```python
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

@app.get("/tickets/{ticket_id}")
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    ...
```

`Depends(get_db)` tells FastAPI to call the dependency and inject the yielded database session into the endpoint.

Request lifecycle:

1. Client sends an API request.
2. FastAPI identifies the database dependency.
3. `get_db()` creates a session.
4. The endpoint receives the session.
5. SQLAlchemy performs database operations.
6. The dependency cleanup closes the session.

This avoids manually creating a session inside every endpoint.

## 6. SQLAlchemy CRUD operations

CRUD means:

- Create
- Read
- Update
- Delete

### 6.1 Create

```python
new_ticket = Ticket(
    customer_name="John",
    description="Cannot log in to my account",
    category="Account Access",
    priority="High",
)

db.add(new_ticket)
db.commit()
db.refresh(new_ticket)
```

Explanation:

- `Ticket(...)`: creates a Python model object.
- `db.add()`: stages the object for insertion.
- `db.commit()`: flushes pending changes and commits the transaction.
- `db.refresh()`: reloads the object from the database.

### 6.2 Read

```python
ticket = db.query(Ticket).filter(
    Ticket.ticket_id == ticket_id
).first()
```

Equivalent SQL:

```sql
SELECT *
FROM tickets
WHERE ticket_id = 1
LIMIT 1;
```

- `query(Ticket)`: starts a query for Ticket records.
- `filter()`: applies a condition.
- `first()`: returns the first matching record or None.

Always handle missing records appropriately.

```python
if ticket is None:
    raise HTTPException(
        status_code=404,
        detail="Ticket not found",
    )
```

### 6.3 Update

```python
ticket = db.query(Ticket).filter(
    Ticket.ticket_id == 1
).first()

if ticket is None:
    raise HTTPException(
        status_code=404,
        detail="Ticket not found",
    )

ticket.status = "In Progress"

db.commit()
db.refresh(ticket)
```

Equivalent SQL:

```sql
UPDATE tickets
SET status = 'In Progress'
WHERE ticket_id = 1;
```

SQLAlchemy tracks changes to ORM objects loaded in a session. This is called dirty tracking.

When the transaction is committed, the changes are flushed to the database.

### 6.4 Delete

```python
ticket = db.query(Ticket).filter(
    Ticket.ticket_id == 1
).first()

if ticket is None:
    raise HTTPException(
        status_code=404,
        detail="Ticket not found",
    )

db.delete(ticket)
db.commit()
```

Equivalent SQL:

```sql
DELETE FROM tickets
WHERE ticket_id = 1;
```

`db.delete()` marks the object for deletion. The deletion becomes permanent after a successful commit.

## 7. Transactions: Commit and Rollback

A transaction groups database operations into a unit of work.

### 7.1 Commit

```python
db.commit()
```

Commits the current transaction, making its changes permanent.

### 7.2 Rollback

```python
db.rollback()
```

Cancels uncommitted transaction changes and resets the failed transaction state.

### 7.3 Example

```python
try:
    ticket.status = "Closed"
    db.commit()
    db.refresh(ticket)

except Exception:
    db.rollback()
    raise
```

If the commit fails, rollback is needed before reusing the session.

### 7.4 PostgreSQL rollback exercise

Start PostgreSQL:

```powershell
docker compose exec db psql -U copilot_user -d copilot_db
```

Check tickets:

```sql
SELECT ticket_id, customer_name, status
FROM tickets
ORDER BY ticket_id;
```

Choose an existing ticket ID and run:

```sql
BEGIN;

UPDATE tickets
SET status = 'Closed'
WHERE ticket_id = 1;

SELECT ticket_id, status
FROM tickets
WHERE ticket_id = 1;

ROLLBACK;
```

Verify the original status:

```sql
SELECT ticket_id, status
FROM tickets
WHERE ticket_id = 1;
```

Exit:

```sql
\q
```

Rollback restores the database state that existed before the transaction began.

## 8. SQLAlchemy relationships

A real support system often has one customer with multiple tickets.

Instead of repeatedly storing customer information in every ticket, we can create a separate customers table.

Example:

Customers:

| customer_id | name |
|---:|---|
| 1 | John |
| 2 | Sarah |

Tickets:

| ticket_id | customer_id | description |
|---:|---:|---|
| 101 | 1 | Login issue |
| 102 | 1 | Payment issue |
| 103 | 2 | Product question |

This is a one-to-many relationship.

### Example model definitions

```python
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    tickets = relationship(
        "Ticket",
        back_populates="customer",
    )


class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
    )

    customer = relationship(
        "Customer",
        back_populates="tickets",
    )
```

`ForeignKey` establishes a database-level reference.

`relationship()` provides an ORM-level way to navigate between related objects.

Examples:

```python
customer.tickets
ticket.customer
```

**Important:** This is a learning example, not a replacement for our current Ticket model. Introducing relationships into the existing project requires a database schema migration and changes to API schemas and tests.

## 9. Query optimization

When databases grow, query efficiency becomes important.

### 9.1 Avoid loading unnecessary records

Inefficient:

```python
all_tickets = db.query(Ticket).all()
first_twenty = all_tickets[:20]
```

This loads every ticket before Python takes the first 20.

Better:

```python
tickets = (
    db.query(Ticket)
    .order_by(Ticket.ticket_id)
    .offset(0)
    .limit(20)
    .all()
)
```

Equivalent SQL:

```sql
SELECT *
FROM tickets
ORDER BY ticket_id
LIMIT 20 OFFSET 0;
```

This is database-side pagination.

Our API already supports pagination through `skip` and `limit`.

### 9.2 Select only required columns

```python
tickets = db.query(
    Ticket.ticket_id,
    Ticket.status,
).all()
```

Equivalent SQL:

```sql
SELECT ticket_id, status
FROM tickets;
```

This avoids retrieving unnecessary columns.

### 9.3 Indexes

Indexes help PostgreSQL find records efficiently.

Example:

```sql
SELECT *
FROM tickets
WHERE ticket_id = 100;
```

The primary-key index helps PostgreSQL locate the matching record.

Indexes also have costs:

- Consume storage.
- Increase work during INSERT, UPDATE, and DELETE.
- Need maintenance.

Don't create indexes on every column automatically.

## 10. SQLAlchemy SQL logging

SQLAlchemy can display the SQL statements it generates.

Temporarily modify `app/database.py`:

```python
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=True,
)
```

Restart the API:

```powershell
docker compose up -d --build
```

View API logs:

```powershell
docker compose logs -f api
```

Execute a request through:

```text
http://localhost:8000/docs
```

SQLAlchemy prints the SQL statements generated by the ORM.

After testing, disable SQL logging:

```python
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)
```

Avoid enabling verbose SQL logging in production because logs can be noisy and may expose sensitive query parameters.

## 11. Useful commands

### Start containers

```powershell
docker compose up -d
```

### Check containers

```powershell
docker compose ps
```

### View API logs

```powershell
docker compose logs -f api
```

### Open PostgreSQL

```powershell
docker compose exec db psql -U copilot_user -d copilot_db
```

### Inspect tables

```sql
\dt
```

### Inspect table structure

```sql
\d tickets
```

### View ticket records

```sql
SELECT * FROM tickets ORDER BY ticket_id;
```

### Exit PostgreSQL

```sql
\q
```

## 12. Best practices

1. Use environment variables for database configuration.
2. Never commit `.env` or credentials.
3. Use a session per request and close it reliably.
4. Commit successful transactions explicitly.
5. Roll back failed transactions.
6. Handle missing records with appropriate HTTP errors.
7. Use pagination for potentially large result sets.
8. Select only the columns required.
9. Add indexes based on actual query patterns.
10. Use database migrations when modifying existing schemas.
11. Keep SQLAlchemy models separate from Pydantic API schemas.
12. Avoid exposing sensitive SQL parameters in production logs.

## 13. Troubleshooting

### Database connection refused

Possible causes:

- PostgreSQL container is not running.
- Incorrect host or port.
- Incorrect Docker service name.
- Database is still starting.

Commands:

```powershell
docker compose ps
docker compose logs db
```

### Authentication failure

Check:

- Database username.
- Database password.
- Environment variable values.
- Whether Docker Compose has been recreated after configuration changes.

Never paste real credentials into shared logs or messages.

### Table does not exist

Check table names:

```sql
\dt
```

Check whether SQLAlchemy model metadata was imported before `Base.metadata.create_all()`.

Remember: `create_all()` creates missing tables; it does not migrate existing table structures.

### Transaction is aborted

After a failed database transaction, execute:

```python
db.rollback()
```

before attempting further operations with the session.

## 14. Day 12 completion checklist

- [ ] Understand SQLAlchemy Engine.
- [ ] Understand Session and sessionmaker.
- [ ] Understand Base and ORM models.
- [ ] Understand database configuration.
- [ ] Understand FastAPI dependency injection.
- [ ] Understand create, read, update, and delete.
- [ ] Understand commit and rollback.
- [ ] Understand primary keys and foreign keys.
- [ ] Understand one-to-many relationships.
- [ ] Understand pagination and query optimization.
- [ ] Understand indexes.
- [ ] Understand SQL logging.
- [ ] Practise PostgreSQL rollback.
- [ ] Review the actual project database.py and models.py files.

## 15. Interview questions

1. What is SQLAlchemy?
2. What is the difference between an Engine and a Session?
3. What is sessionmaker?
4. What is declarative_base?
5. How does FastAPI dependency injection work with database sessions?
6. What is the difference between flush and commit?
7. What is the purpose of rollback?
8. What is dirty tracking?
9. What is the difference between a SQLAlchemy model and a Pydantic schema?
10. What is a foreign key?
11. What is a one-to-many relationship?
12. Why is pagination important?
13. What is an index?
14. Why should we avoid retrieving unnecessary columns?
15. What does SQLAlchemy echo=True do?

## 16. Key takeaway

SQLAlchemy provides the database access layer for our Enterprise AI Copilot.

FastAPI handles HTTP requests, SQLAlchemy manages database operations, and PostgreSQL stores persistent application data.

Understanding these layers is essential for building reliable, scalable, production-oriented backend services.
