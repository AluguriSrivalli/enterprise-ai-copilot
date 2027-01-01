# PostgreSQL Indexes and EXPLAIN

## What an index is
An index is a data structure PostgreSQL may use to locate rows without scanning the whole table. Think of a textbook index pointing to pages.

Indexes can improve suitable reads, filters, joins, and ordering. They also use storage and add work to INSERT, UPDATE, and DELETE. More indexes are not always better.

## Primary-key index
When a primary key is created, PostgreSQL automatically creates a unique index to enforce uniqueness and non-NULL values.
```sql
CREATE TABLE example (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
```

## Inspect indexes
```sql
SELECT schemaname, tablename, indexname, indexdef
FROM pg_indexes
WHERE tablename = 'tickets';
```
`pg_indexes` is a built-in system view for the currently connected database.

The project's table inspection showed:
- `tickets_pkey`: primary-key index on `ticket_id`.
- `ix_tickets_ticket_id`: another index on `ticket_id`.

The second may be redundant because the primary-key index already indexes the same column. Confirm model definitions and index definitions before changing anything.

## Create an index
```sql
CREATE INDEX idx_tickets_priority
ON tickets(priority);
```
PostgreSQL creates a B-tree index by default. Create indexes based on real query patterns, not automatically on every column.

## EXPLAIN
```sql
EXPLAIN
SELECT *
FROM tickets
WHERE priority = 'High';
```
EXPLAIN shows the planned execution steps without executing the query.

Common plan nodes:
- `Seq Scan`: scans table rows.
- `Index Scan`: uses an index and fetches table rows.
- `Index Only Scan`: may satisfy the query from index data, depending on visibility information.
- `Bitmap Index Scan` / `Bitmap Heap Scan`: uses a bitmap to identify matching row locations.

A sequential scan is not necessarily bad. For a small table or a query returning many rows, it may be cheaper.

## EXPLAIN ANALYZE
```sql
EXPLAIN ANALYZE
SELECT *
FROM tickets
WHERE priority = 'High';
```
This executes the query and reports actual runtime details. SELECT is read-only, but EXPLAIN ANALYZE on INSERT/UPDATE/DELETE really performs the modification unless safely rolled back in a transaction. Be cautious.

## Statistics
```sql
ANALYZE tickets;
```
This updates planner statistics for the table. It is different from `EXPLAIN ANALYZE`, which executes a query and reports actual execution information.

## Why an index may not be used
- Table is small.
- Filter matches a large share of rows.
- Index lookups would cause many row fetches.
- Planner estimates favor a sequential scan.

The planner chooses a plan based on estimated cost; an existing index is not guaranteed to be used.

## Good index design
- Primary keys already have unique indexes.
- Avoid duplicate indexes without demonstrated need.
- Consider selective filter and join columns.
- Composite index column order matters.
- Measure with representative data and inspect plans.
- Use migrations for managed schema changes.

## Troubleshooting
If an index exists but PostgreSQL chooses Seq Scan, this may be correct. Check table size, selectivity, statistics, and the full plan before changing indexes. If index creation fails, check duplicate names, table/column spelling, and permissions.
