# sqlite — FTS5 virtual table bm25 match tokenize porter

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### Order FTS5 matches by bm25()

Source: https://www.sqlite.org/fts5.html

Use the bm25() auxiliary function to return matches in order from best to worst. The function returns a real value where better matches have numerically lower values.

```sql
SELECT * FROM ft WHERE ft MATCH ? ORDER BY bm25(ft)
```

--------------------------------

### 5.1. Built-in Auxiliary Functions > 5.1.1. The bm25() function

Source: https://www.sqlite.org/fts5.html

The built-in auxiliary function bm25() returns a real value indicating how well the current row matches the full-text query. The better the match, the numerically smaller the value returned. A query such as the following may be used to return matches in order from best to worst match:

--------------------------------

### Create FTS5 tables using the porter tokenizer

Source: https://www.sqlite.org/fts5.html

Use the porter tokenizer to apply English stemming to tokens from an underlying tokenizer. By default it wraps unicode61; extra arguments after 'porter' specify the underlying tokenizer and its options.

```sql
-- Two ways to create an FTS5 table that uses the porter tokenizer to
-- stem the output of the default tokenizer (unicode61). 
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = porter);
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = 'porter unicode61');

-- A porter tokenizer used to stem the output of the unicode61 tokenizer,
-- with diacritics removed before stemming.
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = 'porter unicode61 remove_diacritics 1');
```

--------------------------------

### 4.3. Tokenizers

Source: https://www.sqlite.org/fts5.html

The CREATE VIRTUAL TABLE "tokenize" option is used to configure the specific tokenizer used by the FTS5 table. The option argument must be either an FTS5 bareword, or an SQL text literal. The text of the argument is itself treated as a white-space series of one or more FTS5 barewords or SQL text literals. The first of these is the name of the tokenizer to use. The second and subsequent list elements, if they exist, are arguments passed to the tokenizer implementation.

--------------------------------

### Configure FTS5 tokenizer with tokenize option

Source: https://www.sqlite.org/fts5.html

Use the tokenize option in CREATE VIRTUAL TABLE to specify the tokenizer. The argument must be an FTS5 bareword or SQL text literal; tokenizer names and arguments must be quoted with single quotes. The example shows equivalent forms and two failing forms.

```sql
-- The following are all equivalent
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = 'porter ascii');
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = "porter ascii");
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = "'porter' 'ascii'");
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = '''porter'' ''ascii''');

-- But this will fail:
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = '"porter" "ascii"');

-- This will fail too:
CREATE VIRTUAL TABLE ft USING fts5(x, tokenize = 'porter' 'ascii');
```
