# sqlite — foreign keys pragma busy_timeout backup api trigger

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### sqlite3_busy_timeout

Source: https://www.sqlite.org/capi3ref.html

Sets a busy handler that sleeps for a specified amount of time when a table is locked. The handler will sleep multiple times until at least "ms" milliseconds of sleeping have accumulated. After at least "ms" milliseconds of sleeping, the handler returns 0 which causes sqlite3_step() to return SQLITE_BUSY. Calling this routine with an argument less than or equal to zero turns off all busy handlers.

```APIDOC
## int sqlite3_busy_timeout(sqlite3*, int ms);

### Description
This routine sets a busy handler that sleeps for a specified amount of time when a table is locked. The handler will sleep multiple times until at least "ms" milliseconds of sleeping have accumulated. After at least "ms" milliseconds of sleeping, the handler returns 0 which causes sqlite3_step() to return SQLITE_BUSY.

Calling this routine with an argument less than or equal to zero turns off all busy handlers.

There can only be a single busy handler for a particular database connection at any given moment. If another busy handler was defined (using sqlite3_busy_handler()) prior to calling this routine, that other busy handler is cleared.

### Method
C API function

### Endpoint
int sqlite3_busy_timeout(sqlite3*, int ms);

### Parameters
- **sqlite3\*** - The database connection.
- **ms** (int) - The number of milliseconds to sleep.

### Response
- Returns an integer result code.

### See Also
- PRAGMA busy_timeout
```

--------------------------------

### PRAGMA busy_timeout Implementation

Source: https://www.sqlite.org/src/artifact/88f1eb1859464f64?proof=79f09.20.79527838428b2efb.1802109

Implements the busy_timeout pragma by calling sqlite3_busy_timeout with the given value and returning the current timeout. Setting to 0 or negative disables the timeout.

```c
  /*case PragTyp_BUSY_TIMEOUT*/ default: {
    int n = 0;
    assert( pPragma->ePragTyp==PragTyp_BUSY_TIMEOUT );
    if( zRight && sqlite3GetInt32(zRight,&n) ){
      sqlite3_busy_timeout(db, n);
    }
    returnSingleInt(v, db->busyTimeout);
    break;
  }
```

--------------------------------

### Check and toggle foreign key enforcement with PRAGMA foreign_keys

Source: https://www.sqlite.org/foreignkeys.html

This session shows how to query the current foreign key enforcement status and turn it on or off. The PRAGMA returns 0 when disabled and 1 when enabled.

```sqlite
sqlite> PRAGMA foreign_keys;
0
sqlite> PRAGMA foreign_keys = ON;
sqlite> PRAGMA foreign_keys;
1
sqlite> PRAGMA foreign_keys = OFF;
sqlite> PRAGMA foreign_keys;
0
```

--------------------------------

### PRAGMA analysis_limit and busy_timeout implementation in pragma.c

Source: https://www.sqlite.org/src/file?ci=ca59ebaf9ed4efe5&name=src%2Fpragma.c&proof=79f0a.20.0a2ece978ae03e1f.130176

C source code from SQLite's pragma.c showing the implementation of PRAGMA analysis_limit and PRAGMA busy_timeout. The analysis_limit case scales back the limit when there are many tables and indexes, while busy_timeout calls sqlite3_busy_timeout and returns the current timeout.

```c
        if( opMask & 0x01 ){
          int r1 = sqlite3GetTempReg(pParse);
          sqlite3VdbeAddOp4(v, OP_String8, 0, r1, 0, zSubSql, P4_DYNAMIC);
          sqlite3VdbeAddOp2(v, OP_ResultRow, r1, 1);
        }else{
          sqlite3VdbeAddOp4(v, OP_SqlExec, nLimit ? 0x02 : 00, nLimit, 0,
                            zSubSql, P4_DYNAMIC);
        }
      }
    }
    sqlite3VdbeAddOp0(v, OP_Expire);

    /* In a schema with a large number of tables and indexes, scale back
    ** the analysis_limit to avoid excess run-time in the worst case.
    */
    if( !db->mallocFailed && nLimit>0 && nBtree>100 ){
      int iAddr, iEnd;
      VdbeOp *aOp;
      nLimit = 100*nLimit/nBtree;
      if( nLimit<100 ) nLimit = 100;
      aOp = sqlite3VdbeGetOp(v, 0);
      iEnd = sqlite3VdbeCurrentAddr(v);
      for(iAddr=0; iAddr<iEnd; iAddr++){
        if( aOp[iAddr].opcode==OP_SqlExec ) aOp[iAddr].p2 = nLimit;
      }
    }
    break;
  }

  /*
  **   PRAGMA busy_timeout
  **   PRAGMA busy_timeout = N
  **
  ** Call sqlite3_busy_timeout(db, N).  Return the current timeout value
  ** if one is set.  If no busy handler or a different busy handler is set
  ** then 0 is returned.  Setting the busy_timeout to 0 or negative
  ** disables the timeout.
  */
  /*case PragTyp_BUSY_TIMEOUT*/ default: {
    int n = 0;
    assert( pPragma->ePragTyp==PragTyp_BUSY_TIMEOUT );
    if( zRight && sqlite3GetInt32(zRight,&n) ){
      sqlite3_busy_timeout(db, n);
    }
    returnSingleInt(v, db->busyTimeout);
    break;
  }
```

--------------------------------

### Online Backup API.

Source: https://www.sqlite.org/capi3ref.html

If sqlite3_backup_step() cannot obtain a required file-system lock, then the busy-handler function is invoked (if one is specified). If the busy-handler returns non-zero before the lock is available, then SQLITE_BUSY is returned to the caller. In this case the call to sqlite3_backup_step() can be retried later. If the source database connection is being used to write to the source database when sqlite3_backup_step() is called, then SQLITE_LOCKED is returned immediately. Again, in this case the call to sqlite3_backup_step() can be retried later on. If SQLITE_IOERR_XXX, SQLITE_NOMEM, or SQLITE_READONLY is returned, then there is no point in retrying the call to sqlite3_backup_step(). These errors are considered fatal. The application must accept that the backup operation has failed and pass the backup operation handle to the sqlite3_backup_finish() to release associated resources.
