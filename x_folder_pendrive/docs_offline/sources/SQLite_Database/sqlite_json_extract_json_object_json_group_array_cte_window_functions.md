# sqlite — json_extract json_object json_group_array cte window functions

- Category: SQLite_Database
- Library ID: /websites/sqlite_docs
- Source: Context7 MCP

### Window Function Bug Tests

Source: https://www.sqlite.org/src/info/5ea84759434be2f8?proof=79f09.20.3a2226216789cfb7.850918

# The case from the bug report.
do_execsql_test 83.1 {
  SELECT json_object('k', json_group_array(1)), count(*) OVER ();
} {{{"k":[1]}} 1}
# GROUP BY queries with various window definitions.
do_execsql_test 83.2 {
  SELECT a, json_object('k', json_group_array(b)), count(*) OVER ()
  FROM t1 GROUP BY a ORDER BY a;
} {1 {{"k":["x","y"]}} 2 2 {{"k":["z"]}} 2}
do_execsql_test 83.3 {
  SELECT a, json_array(json_group_array(b), sum(a)),
         row_number() OVER (ORDER BY a DESC)
  FROM t1 GROUP BY a ORDER BY a;
} {1 {[["x","y"],2]} 2 2 {[["z"],2]} 1}
do_execsql_test 83.4 {
  SELECT a, json_object('k', json_group_object(b, a)),
         rank() OVER (PARTITION BY a % 2 ORDER BY a)
  FROM t1 GROUP BY a ORDER BY a;
} {1 {{"k":{"x":1,"y":1}}} 1 2 {{"k":{"z":2}}} 1}

--------------------------------

### Test json_group_array with ORDER BY in window

Source: https://www.sqlite.org/src/info/ab8fbcfdf6436c28?proof=79f09.20.9ae936bb35e61915.444321

Verifies json_group_array used as a window function with ORDER BY and count(*) OVER ().

```sql
do_execsql_test 83.5 {
  SELECT json_object('k', json_group_array(b) OVER (ORDER BY b)),
         count(*) OVER ()
  FROM t1;
} {
  {{"k":["x"]}} 3 {{"k":["x","y"]}} 3 {{"k":["x","y","z"]}} 3
}
```

--------------------------------

### json_extract(json,path,...)

Source: https://www.sqlite.org/json1.html

The json_extract() function extracts values from a JSON string using the specified paths and returns them as JSON.

```APIDOC
## json_extract(json,path,...)

### Description
The json_extract() function extracts values from a JSON string using the specified paths and returns them as JSON.

### Method
SQL function

### Parameters
- **json** (string) - Required - The JSON string.
- **path** (string) - Required - The path to extract.
- **...** (string) - Optional - Additional paths to extract.

### Response
- **string** - The extracted JSON values.
```

--------------------------------

### json_group_array(X)

Source: https://www.sqlite.org/json1.html

The json_group_array(X) function is an aggregate SQL function that returns a JSON array comprised of all X values in the aggregation. It returns a valid JSON array even if there are no valid input rows, in which case the resulting array is empty. The json_group_array() function includes all inputs in the resulting array, even NULL inputs.

```APIDOC
## json_group_array(X)

### Description
The json_group_array(X) function is an aggregate SQL function that returns a JSON array comprised of all X values in the aggregation. It returns a valid JSON array even if there are no valid input rows, in which case the resulting array is empty. The json_group_array() function includes all inputs in the resulting array, even NULL inputs.

### Parameters
- **X** (any) - Required - The value to include in the JSON array.

### Returns
A JSON array containing all X values from the aggregation.
```

--------------------------------

### Test 83.1: JSON subtype preservation with window function

Source: https://www.sqlite.org/src/info/ab8fbcfdf6436c28?proof=79f09.20.9ae936bb35e61915.444321

Tests that JSON value from json_group_array is preserved when used in json_object with a window function. Expects JSON object with array.

```sql
do_execsql_test 83.1 {
  SELECT json_object('k', json_group_array(1)), count(*) OVER ();
} {{{{"k":[1]}} 1}
```
