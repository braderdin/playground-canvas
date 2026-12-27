# sqlite — fts5 snippet highlight rank prefix trigram optimize

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### 5.1. Built-in Auxiliary Functions

Source: https://www.sqlite.org/fts5.html

FTS5 provides three built-in auxiliary functions:

- The bm25() auxiliary function returns a real value reflecting the accuracy of the current match. Better matches are assigned numerically lower values.
- The highlight() auxiliary function returns a copy of the text from one of the columns of the current match with each instance of a queried term within the result surrounded by specified markup (for example "<b>" and "</b>").
- The snippet() auxiliary function selects a short fragment of text from one of the columns of the matched row and returns it with each instance of a queried term surrounded by markup in the same manner as the highlight() function. The fragment of text is selected so as to maximize the number of distinct queried terms it contains. Higher weight is given to snippets that occur at the start of a column value, or that immediately follow "." or ":" characters in the text.
- The fts5\_get\_locale() auxiliary function is used to retrieve the locale, if any, associated with a value stored in an FTS5 table.

--------------------------------

### 5.1.3. The snippet() function

Source: https://www.sqlite.org/fts5.html

The snippet() function is similar to highlight(), except that instead of returning entire column values, it automatically selects and extracts a short fragment of document text to process and return. The snippet() function must be passed five parameters following the table name argument:

1. An integer indicating the index of the FTS table column to select the returned text from. Columns are numbered from left to right starting at zero. A negative value indicates that the column should be automatically selected.
2. The text to insert before each phrase match within the returned text.
3. The text to insert after each phrase match within the returned text.
4. The text to add to the start or end of the selected text to indicate that the returned text does not occur at the start or end of its column, respectively.
5. The maximum number of tokens in the returned text. This must be greater than zero and equal to or less than 64.

--------------------------------

### Create and query an FTS5 table with the trigram tokenizer

Source: https://www.sqlite.org/fts5.html

The trigram tokenizer enables substring matching instead of token matching. Queries can match any sequence of characters within a row.

```sql
CREATE VIRTUAL TABLE tri USING fts5(a, tokenize="trigram");
INSERT INTO tri VALUES('abcdefghij KLMNOPQRST uvwxyz');

-- The following queries all match the single row in the table
SELECT * FROM tri('cdefg');
SELECT * FROM tri('cdefg AND pqr');
SELECT * FROM tri('"hij klm" NOT stuv');
```

--------------------------------

### Test snippet() and highlight() with UNINDEXED column and detail=none

Source: https://www.sqlite.org/src/artifact/ee370335a0149a00?proof=79f09.20.c651d6ceab27f4e5.224745

Creates an FTS5 table with an UNINDEXED column and detail=none, then tests snippet() and highlight() with various column indices. highlight() with -1 returns an empty string.

```tcl
do_execsql_test 16.0 {
  CREATE VIRTUAL TABLE t1 USING fts5(a, b UNINDEXED, detail=none);
  INSERT INTO t1 VALUES ('one two zeta three four', 'x y zeta');
}
```

```tcl
do_execsql_test 16.1 {
  SELECT snippet(t1, -1, '[', ']', '..', 3) FROM t1('zeta');
} {{one two [zeta]..}}
```

```tcl
do_execsql_test 16.2 {
  SELECT highlight(t1, 1, '[', ']') FROM t1('zeta');
} {{x y zeta}}
```

```tcl
do_execsql_test 16.3 {
  SELECT highlight(t1, 0, '[', ']') FROM t1('zeta');
} {{one two [zeta] three four}}
```

```tcl
do_execsql_test 16.4 {
  SELECT highlight(t1, -1, '[', ']') FROM t1('zeta');
} {{}}
```

--------------------------------

### 4.3.4. The Trigram Tokenizer

Source: https://www.sqlite.org/fts5.html

The trigram tokenizer extends FTS5 to support substring matching in general, instead of the usual token matching. When using the trigram tokenizer, a query or phrase token may match any sequence of characters within a row, not just a complete token. For example:
