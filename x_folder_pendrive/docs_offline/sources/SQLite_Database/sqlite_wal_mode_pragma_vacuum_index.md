# sqlite — WAL mode pragma vacuum index

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### 3. RBU Vacuum > 3.1. RBU Vacuum Limitations

Source: https://www.sqlite.org/rbu.html

## 3.1. RBU Vacuum Limitations

When compared with SQLite's built-in VACUUM command, RBU Vacuum has the following limitations:

- It may not be used on a database that contains indexes on expressions.

- The database being vacuumed may not be in WAL mode.

--------------------------------

### Test 2.1.0-2.1.4: Vacuum WAL mode database error

Source: https://www.sqlite.org/src/file?ci=ad4ee20509dc4e28&name=ext%2Frbu%2Frbuvacuum.test&proof=79f0b.20.d0efe36f5afbfc22.1341319

Attempts to vacuum a database in WAL mode, expecting SQLITE_ERROR and specific error messages.

```tcl
do_execsql_test 2.1.0 {
  CREATE TABLE t1(a, b);
  INSERT INTO t1 VALUES(1, 2);
  INSERT INTO t1 VALUES(3, 4);
  INSERT INTO t1 VALUES(5, 6);
  INSERT INTO t1 VALUES(7, 8);
  PRAGMA journal_mode = wal;
  INSERT INTO t1 VALUES(9, 10);
} wal
do_test 2.1.1 {
  sqlite3rbu_vacuum rbu test.db state.db
  rbu step
} {SQLITE_ERROR}
do_test 2.1.2 {
  list [catch { rbu close } msg] $msg
} {1 {SQLITE_ERROR - cannot vacuum wal mode database}}

do_test 2.1.3 {
  sqlite3rbu_vacuum rbu test.db state.db
  rbu step
} {SQLITE_ERROR}
do_test 2.1.4 {
  list [catch { rbu close_no_error } msg] $msg
} {1 SQLITE_ERROR}
```

--------------------------------

### Activate WAL mode with PRAGMA journal_mode=WAL

Source: https://www.sqlite.org/wal.html

Use this pragma to convert a database connection from the default DELETE journal mode to WAL mode. The pragma returns the new journal mode as a string; on success it returns "wal". If the conversion fails (e.g., due to VFS limitations), the journal mode remains unchanged and the prior mode is returned.

```sql
PRAGMA journal_mode=WAL;
```

--------------------------------

### PRAGMA journal_mode implementation

Source: https://www.sqlite.org/src/artifact/88f1eb1859464f64?proof=79f09.20.79527838428b2efb.1802109

Handles PRAGMA [schema.]journal_mode with optional delete, persist, off, truncate, memory, or wal argument. Queries the current mode when no argument is given; disallows OFF in defensive mode by falling back to a query.

```c
  /*
  **  PRAGMA [schema.]journal_mode
  **  PRAGMA [schema.]journal_mode =
  **                      (delete|persist|off|truncate|memory|wal|off)
  */
  case PragTyp_JOURNAL_MODE: {
    int eMode;        /* One of the PAGER_JOURNALMODE_XXX symbols */
    int ii;           /* Loop counter */

    if( zRight==0 ){
      /* If there is no "=MODE" part of the pragma, do a query for the
      ** current mode */
      eMode = PAGER_JOURNALMODE_QUERY;
    }else{
      const char *zMode;
      int n = sqlite3Strlen30(zRight);
      for(eMode=0; (zMode = sqlite3JournalModename(eMode))!=0; eMode++){
        if( sqlite3StrNICmp(zRight, zMode, n)==0 ) break;
      }
      if( !zMode ){
        /* If the "=MODE" part does not match any known journal mode,
        ** then do a query */
        eMode = PAGER_JOURNALMODE_QUERY;
      }
      if( eMode==PAGER_JOURNALMODE_OFF && (db->flags & SQLITE_Defensive)!=0 ){
        /* Do not allow journal-mode "OFF" in defensive since the database
        ** can become corrupted using ordinary SQL when the journal is off */
        eMode = PAGER_JOURNALMODE_QUERY;
      }
    }
    if( eMode==PAGER_JOURNALMODE_QUERY && pId2->n==0 ){
      /* Convert "PRAGMA journal_mode" into "PRAGMA main.journal_mode" */
      iDb = 0;
      pId2->n = 1;
    }
    for(ii=db->nDb-1; ii>=0; ii--){
      if( db->aDb[ii].pBt && (ii==iDb || pId2->n==0) ){
        sqlite3VdbeUsesBtree(v, ii);
        sqlite3VdbeAddOp3(v, OP_JournalMode, ii, 1, eMode);
      }
    }
    sqlite3VdbeAddOp2(v, OP_ResultRow, 1, 1);
    break;
  }
```

--------------------------------

### Change out of WAL mode using PRAGMA journal_mode=DELETE

Source: https://www.sqlite.org/wal.html

Use this pragma to explicitly switch the database out of WAL mode. It reverts the database file format version numbers to 1, allowing older SQLite versions to access the file.

```sql
PRAGMA journal_mode=DELETE;
```
