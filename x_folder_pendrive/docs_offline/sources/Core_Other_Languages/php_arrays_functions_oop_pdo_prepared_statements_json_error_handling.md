# php — arrays functions oop pdo prepared statements json error handling

- Category: Core_Other_Languages
- Library ID: /php/doc-en
- Source: Context7 MCP

### PDO::prepare

Source: https://github.com/php/doc-en

Prepares a statement for execution and returns a statement object. The statement template can contain zero or more named or question mark parameter markers.

```APIDOC
## PDO::prepare

### Description
Prepares an SQL statement to be executed by the `PDOStatement::execute` method. The statement template can contain zero or more named (:name) or question mark (?) parameter markers for which real values will be substituted when the statement is executed.

### Method
prepare

### Signature
```php
public PDOStatement|false PDO::prepare(string $query, array $options = [])
```

### Parameters
- **query** (string) - Required - This must be a valid SQL statement template for the target database server.
- **options** (array) - Optional - This array holds one or more key=value pairs to set attribute values for the PDOStatement object that this method returns. You would most commonly use this to set the `PDO::ATTR_CURSOR` value to `PDO::CURSOR_SCROLL`.

### Returns
If the database server successfully prepares the statement, returns a `PDOStatement` object. If the database server cannot successfully prepare the statement, returns `false` or emits `PDOException` (depending on error handling).
```

--------------------------------

### Handle PDOStatement execution errors with ERRMODE_EXCEPTION

Source: https://github.com/php/doc-en

Wraps prepare/execute in a try-catch to log PDOException messages when ERRMODE_EXCEPTION is enabled. The comment notes a possible SQLSTATE error like 'Column not found'.

```php
<?php
// Error handling with ERRMODE_EXCEPTION
try {
    $stmt = $pdo->prepare('SELECT * FROM users WHERE id = :id');
    $stmt->execute([':id' => 404]);
} catch (PDOException $e) {
    // e.g. SQLSTATE[42S22]: Column not found
    error_log($e->getMessage());
}
```

--------------------------------

### PDOStatement::execute

Source: https://github.com/php/doc-en

Executes a prepared statement. If the prepared statement included parameter markers, either PDOStatement::bindParam and/or PDOStatement::bindValue has to be called to bind variables or values to the parameter markers, or an array of input-only parameter values has to be passed.

```APIDOC
## PDOStatement::execute

### Description
Executes a prepared statement. If the prepared statement included parameter markers, either PDOStatement::bindParam and/or PDOStatement::bindValue has to be called to bind variables or values to the parameter markers, or an array of input-only parameter values has to be passed.

### Signature
```php
public bool PDOStatement::execute(array|null $params = null)
```

### Parameters
- **params** (array|null) - Optional - An array of values with as many elements as there are bound parameters in the SQL statement being executed. All values are treated as `PDO::PARAM_STR`. Multiple values cannot be bound to a single parameter.

### Returns
- **bool** - Returns `true` on success or `false` on failure.
```

--------------------------------

### json_decode

Source: https://github.com/php/doc-en

Decodes a JSON string and converts it into a PHP value. This function accepts a JSON encoded string and returns the corresponding PHP value, with options for associative arrays, depth, and error handling.

```APIDOC
## json_decode

### Description
Decodes a JSON string and converts it into a PHP value.

### Signature
```php
mixed json_decode(string $json, bool|null $associative = null, int $depth = 512, int $flags = 0)
```

### Parameters
- **json** (string) - Required - The `json` string being decoded. This function only works with UTF-8 encoded strings.
- **associative** (bool|null) - Optional (default: null) - When `true`, JSON objects are returned as associative arrays. When `false`, JSON objects are returned as objects. When `null`, objects are returned as associative arrays or objects depending on whether `JSON_OBJECT_AS_ARRAY` is set in `flags`.
- **depth** (int) - Optional (default: 512) - Maximum nesting depth of the structure being decoded.
- **flags** (int) - Optional (default: 0) - Bitmask of `JSON_*` constants: `JSON_BIGINT_AS_STRING`, `JSON_INVALID_UTF8_SUBSTITUTE`, `JSON_INVALID_UTF8_IGNORE`, `JSON_OBJECT_AS_ARRAY`, `JSON_THROW_ON_ERROR`.

### Returns
mixed - the value encoded in `json` as an appropriate PHP type. Unquoted values `true`, `false` and `null` are returned as `true`, `false` and `null` respectively. `null` is returned if `json` cannot be decoded or if the encoded data is deeper than the nesting limit.

### Throws
`ValueError` if `depth` is outside the allowed range (as of PHP 8.0.0; previously an `E_WARNING` was raised). With `JSON_THROW_ON_ERROR`, a `JsonException` is thrown on decode errors.

### Request Example
```php
<?php
$json = '{"name":"PHP","released":1994}';

var_dump(json_decode($json));                     // object(stdClass)
var_dump(json_decode($json, true));               // array ['name' => 'PHP', ...]
var_dump(json_decode('[1, 2, 3]'));               // [1, 2, 3]
var_dump(json_decode('"quoted string"'));         // "quoted string"
```

```php
<?php
// Strict decoding with JSON_THROW_ON_ERROR
$input = '{"id": 42';

try {
    $decoded = json_decode($input, true, 512, JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    // JSON_ERROR_SYNTAX — unexpected end of input
    http_response_code(400);
    exit('invalid JSON: ' . $e->getMessage());
}
```
```

--------------------------------

### pdo.PDO::prepare

Source: https://github.com/php/doc-en

Prepares a statement for execution and returns a statement object

Prepares an SQL statement to be executed by the `PDOStatement::execute` method. The statement template can contain zero or more named (:name) or question mark (?) parameter markers for which real values will be substituted when the statement is executed. Both named and question mark parameter markers cannot be used within the same statement template; only one or the other parameter style. Use these parameters to bind any user-input, do not include the user-input directly in the query. You must include a unique parameter marker for each value you wish to pass in to the statement when you call `PDOStatement::execute`. You cannot use a named parameter marker of the same name more than once in a prepared statement, unless emulation mode is on.

**Returns**: If the database server successfully prepares the statement, `PDO::prepare` returns a `PDOStatement` object. If the database server cannot successfully prepare the statement, `PDO::prepare` returns `false` or emits `PDOException` (depending on error handling). Emulated prepared statements do not communicate with the database server so `PDO::prepare` does not check the statement.
