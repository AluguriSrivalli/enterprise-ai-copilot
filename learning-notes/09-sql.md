# SQL Fundamentals

## SELECT
```sql
SELECT * FROM tickets;

SELECT ticket_id, customer_name, priority
FROM tickets;
```
`*` selects all columns. In application queries, select only the columns needed when practical.

## WHERE
```sql
SELECT *
FROM tickets
WHERE priority = 'High';
```
Common operators: `=`, `<>`, `>`, `<`, `>=`, `<=`, `AND`, `OR`, `NOT`, `IN`, `BETWEEN`, `LIKE`, `ILIKE`, `IS NULL`.
```sql
SELECT * FROM tickets WHERE priority IN ('High', 'Medium');
SELECT * FROM tickets WHERE customer_name ILIKE '%ravi%';
SELECT * FROM tickets WHERE status IS NULL;
```
`ILIKE` is PostgreSQL's case-insensitive pattern matching operator.

## ORDER BY and LIMIT
```sql
SELECT *
FROM tickets
ORDER BY created_at DESC
LIMIT 5;
```
`ASC` is ascending (default); `DESC` is descending. For stable pagination, add a unique tie-breaker:
```sql
SELECT *
FROM tickets
ORDER BY created_at DESC, ticket_id DESC
LIMIT 10 OFFSET 0;
```

## INSERT
```sql
INSERT INTO tickets (
    customer_name, description, category, priority, status, created_at
)
VALUES (
    'Practice Customer', 'Cannot access dashboard',
    'Technical Issue', 'High', 'Open', NOW()
)
RETURNING ticket_id;
```
`RETURNING` can return generated values. Treat this as practice data and check the target database before inserting.

## UPDATE
```sql
UPDATE tickets
SET status = 'Resolved'
WHERE ticket_id = 123
RETURNING ticket_id, status;
```
Inspect target rows with SELECT before modifying them.

## DELETE
```sql
DELETE FROM tickets
WHERE ticket_id = 123
RETURNING ticket_id;
```
Without WHERE, DELETE removes every row. Always inspect the target first.

## Transactions
```sql
BEGIN;
UPDATE tickets SET status = 'Resolved' WHERE ticket_id = 123;
SELECT ticket_id, status FROM tickets WHERE ticket_id = 123;
ROLLBACK;
```
`COMMIT` saves changes; `ROLLBACK` discards uncommitted changes. Choose the appropriate one; do not execute both for the same transaction.

## Aggregate functions
Common aggregates: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.
```sql
SELECT COUNT(*) FROM tickets;
SELECT MIN(created_at), MAX(created_at) FROM tickets;
```

## GROUP BY and HAVING
```sql
SELECT priority, COUNT(*)
FROM tickets
GROUP BY priority;

SELECT status, COUNT(*)
FROM tickets
GROUP BY status;

SELECT priority, COUNT(*)
FROM tickets
GROUP BY priority
HAVING COUNT(*) > 1;
```
`WHERE` filters rows before grouping. `HAVING` filters groups after aggregation.

## JOINs
INNER JOIN returns matching rows from both tables:
```sql
SELECT t.ticket_id, t.customer_name, c.comment
FROM tickets AS t
INNER JOIN ticket_comments AS c
    ON t.ticket_id = c.ticket_id;
```
LEFT JOIN keeps all left-side rows and matching right-side rows:
```sql
SELECT t.ticket_id, t.customer_name, c.comment
FROM tickets AS t
LEFT JOIN ticket_comments AS c
    ON t.ticket_id = c.ticket_id;
```
RIGHT JOIN keeps all right-side rows. FULL OUTER JOIN keeps rows from both sides. `ticket_comments` is an illustrative table name; it may not exist in this project.

## NULL
NULL means missing or unknown, not zero or an empty string. Use `IS NULL` / `IS NOT NULL`, not `= NULL`.

## Common mistakes
- Missing WHERE in UPDATE/DELETE can affect all rows.
- Ambiguous JOIN columns: qualify with aliases, e.g. `t.ticket_id`.
- Duplicate rows after JOIN: one row may match multiple rows on the other side.
- GROUP BY errors: selected non-aggregated expressions generally need to be grouped.
- NULL comparisons: use `IS NULL`.

## Practice checklist
- [ ] Select all tickets.
- [ ] Select chosen columns.
- [ ] Filter high-priority tickets.
- [ ] Sort by created_at.
- [ ] Count by status.
- [ ] Explain WHERE vs HAVING.
- [ ] Explain INNER vs LEFT JOIN.
- [ ] Practice a transaction and roll it back.
