# PostgreSQL and psql

## PostgreSQL vs SQL vs psql
- PostgreSQL: relational database management system/server.
- SQL: language used to define, query, and modify relational data.
- psql: PostgreSQL interactive command-line client.

## Connect to project database
From PowerShell in project root:
```powershell
docker compose exec db psql -U copilot_user -d copilot_db
```
`-U` selects the database role; `-d` selects the database. A prompt such as `copilot_db=#` indicates the current database.

## psql meta-commands
These begin with a backslash and are psql commands, not SQL:
| Command | Purpose |
|---|---|
| `\l` | List databases |
| `\c database_name` | Connect to a database |
| `\dt` | List visible tables |
| `\dt *.*` | List tables across schemas |
| `\d table_name` | Describe a table |
| `\d+ table_name` | Detailed table description |
| `\di` | List indexes |
| `\dn` | List schemas |
| `\du` | List roles |
| `\conninfo` | Show connection information |
| `\timing` | Toggle query timing |
| `\?` | Help for psql commands |
| `\h` | Help for SQL commands |
| `\q` | Exit psql |

In the actual terminal type one backslash, e.g. `\dt`.

## Database structure
- Database: named database on a PostgreSQL server.
- Schema: namespace grouping objects inside a database.
- Table: rows and columns.
- Row: one record.
- Column: one attribute.
- Constraint: rule such as primary key, NOT NULL, UNIQUE, CHECK, or foreign key.

The project's table is `public.tickets`.

## Ticket table reference
| Column | Type | Meaning |
|---|---|---|
| `ticket_id` | integer | Ticket identifier |
| `customer_name` | varchar(100) | Customer name |
| `description` | text | Issue description |
| `category` | varchar(50) | Category |
| `priority` | varchar(20) | Priority |
| `status` | varchar(20) | Status |
| `created_at` | timestamp with time zone | Creation timestamp with timezone |

The inspected table showed `ticket_id` as primary key and the columns as NOT NULL. Its ID default uses a sequence.

## Primary key
A primary key uniquely identifies each row and cannot be NULL. PostgreSQL automatically creates a unique index to enforce it.

## System catalogs and views
`pg_indexes` is a built-in PostgreSQL system view, available in each PostgreSQL database. It shows index metadata for the database to which the current session is connected; it is not a normal application table.
```sql
SELECT schemaname, tablename, indexname, indexdef
FROM pg_indexes
WHERE schemaname = 'public';
```
Other useful metadata:
```sql
SELECT * FROM pg_tables WHERE schemaname = 'public';
SELECT * FROM pg_views WHERE schemaname = 'public';
SELECT * FROM pg_roles;
SELECT table_name, table_type
FROM information_schema.tables
WHERE table_schema = 'public';
```
`pg_` is a common prefix for PostgreSQL system catalog objects and related views. `information_schema` provides standardized metadata views.

## Context checks
```sql
SELECT current_database();
SELECT current_user;
SELECT version();
SHOW search_path;
```

## Troubleshooting
- **psql not found on host:** use `docker compose exec db psql ...` to run the client in the DB container.
- **Database missing:** list databases with `\l` and verify the configured name before creating anything.
- **Relation missing:** verify `\conninfo`, `\dt`, and schema. Unquoted identifiers fold to lowercase; quoted identifiers are case-sensitive.
- **Permission denied:** check `SELECT current_user;` and required privileges. Do not switch to superuser without a security reason.
