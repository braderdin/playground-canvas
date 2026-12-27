# sqlite — python sqlite3 row_factory transaction upsert

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### 2. Description

Source: https://www.sqlite.org/lang_upsert.html

UPSERT is a clause added to INSERT that causes the INSERT to behave as an UPDATE or a no-op if the INSERT would violate a uniqueness constraint. UPSERT is not standard SQL. UPSERT in SQLite follows the syntax established by PostgreSQL, with generalizations.

An UPSERT is an ordinary INSERT statement that is followed by one or more ON CONFLICT clauses, as shown in the syntax diagram above.

The syntax in between the "ON CONFLICT" and "DO" keywords is called the "conflict target". The conflict target specifies a uniqueness constraint that will trigger the upsert. The conflict target may be omitted on the last ON CONFLICT clause in the INSERT statement, but is required for all other ON CONFLICT clauses.

If the insert operation would cause the conflict target uniqueness constraint to fail, then the insert is omitted and the corresponding DO NOTHING or DO UPDATE operation is performed instead. The ON CONFLICT clauses are checked in the order specified. If the last ON CONFLICT clause omits the conflict target, then it will fire if any uniqueness constraint fails which is not captured by prior ON CONFLICT clauses.

Only a single ON CONFLICT clause, specifically the first ON CONFLICT clause with a matching conflict target, may run for each row of the INSERT. When an ON CONFLICT clause fires, all subsequent ON CONFLICT clauses are bypassed for that one row.

In the case of a multi-row insert, the upsert decision is made separately for each row of the insert.

The UPSERT processing happens only for uniqueness constraints. A "uniqueness constraint" is an explicit UNIQUE or PRIMARY KEY constraint within the CREATE TABLE statement, or a unique index. UPSERT does not intervene for failed NOT NULL, CHECK, or foreign key constraints or for constraints that are implemented using triggers.

Column names in the expressions of a DO UPDATE refer to the original unchanged value of the column, before the attempted INSERT. To use the value that would have been inserted had the constraint not failed, add the special "excluded." table qualifier to the column name.

--------------------------------

### UPSERT with DO UPDATE using excluded table

Source: https://www.sqlite.org/lang_upsert.html

Use when you want to insert a new row or overwrite existing values with the new values. The 'excluded.' prefix refers to the value that would have been inserted had there been no conflict.

```sql
CREATE TABLE phonebook(name TEXT PRIMARY KEY, phonenumber TEXT);
INSERT INTO phonebook(name,phonenumber) VALUES('Alice','704-555-1212')
  ON CONFLICT(name) DO UPDATE SET phonenumber=excluded.phonenumber;
```

--------------------------------

### UPSERT with DO UPDATE to increment count

Source: https://www.sqlite.org/lang_upsert.html

Use when you want to insert a new row or increment a counter if the row already exists. The conflict target is the primary key column 'word'. The expression 'count+1' can also be written as 'vocabulary.count'.

```sql
CREATE TABLE vocabulary(word TEXT PRIMARY KEY, count INT DEFAULT 1);
INSERT INTO vocabulary(word) VALUES('jovial')
  ON CONFLICT(word) DO UPDATE SET count=count+1;
```

--------------------------------

### UPSERT with DO UPDATE and WHERE clause to conditionally update

Source: https://www.sqlite.org/lang_upsert.html

Use when you want to update only if a condition is met, otherwise make the update a no-op. The WHERE clause compares the excluded value with the existing value.

```sql
CREATE TABLE phonebook2(
  name TEXT PRIMARY KEY,
  phonenumber TEXT,
  validDate DATE
);
INSERT INTO phonebook2(name,phonenumber,validDate)
  VALUES('Alice','704-555-1212','2018-05-08')
  ON CONFLICT(name) DO UPDATE SET
    phonenumber=excluded.phonenumber,
    validDate=excluded.validDate
  WHERE excluded.validDate>phonebook2.validDate;
```

--------------------------------

### Artifact fdfec043668edc3412afa8797315373500c844267a4ebdb4cb7ce276e6d6926d

Source: https://www.sqlite.org/src/artifact/fdfec043668edc34

** ^If an [sqlite3] object is destroyed while a transaction is open,
** the transaction is automatically rolled back.
