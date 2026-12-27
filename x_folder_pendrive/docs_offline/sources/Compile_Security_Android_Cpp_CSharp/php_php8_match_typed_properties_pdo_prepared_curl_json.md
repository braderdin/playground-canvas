# php — php8 match typed properties PDO prepared curl json

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /php/doc-en
- Source: Context7 MCP

### pdo.PDO::prepare

Source: https://github.com/php/doc-en

Prepares a statement for execution and returns a statement object

Prepares an SQL statement to be executed by the `PDOStatement::execute` method. The statement template can contain zero or more named (:name) or question mark (?) parameter markers for which real values will be substituted when the statement is executed. Both named and question mark parameter markers cannot be used within the same statement template; only one or the other parameter style. Use these parameters to bind any user-input, do not include the user-input directly in the query. You must include a unique parameter marker for each value you wish to pass in to the statement when you call `PDOStatement::execute`. You cannot use a named parameter marker of the same name more than once in a prepared statement, unless emulation mode is on.

**Returns**: If the database server successfully prepares the statement, `PDO::prepare` returns a `PDOStatement` object. If the database server cannot successfully prepare the statement, `PDO::prepare` returns `false` or emits `PDOException` (depending on error handling). Emulated prepared statements do not communicate with the database server so `PDO::prepare` does not check the statement.

--------------------------------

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

### Prepare and execute a SELECT statement with PDOStatement

Source: https://github.com/php/doc-en

Shows how to use PDO::prepare() and PDOStatement::execute() with a named parameter, then fetch a single row as an associative array. The statement is created via PDO::prepare() because the constructor is private.

```php
<?php
$stmt = $pdo->prepare('SELECT * FROM users WHERE email = :email');
$stmt->execute([':email' => 'a@example.com']);
$user = $stmt->fetch(PDO::FETCH_ASSOC);
```

--------------------------------

### json.json_encode

Source: https://github.com/php/doc-en

Returns the JSON representation of a value.

Returns a string containing the JSON representation of the supplied `value`. If the parameter is an array or object, it will be serialized recursively. If a value to be serialized is an object, then by default only publicly visible properties will be included. Alternatively, a class may implement `JsonSerializable` to control how its values are serialized to JSON. The encoding is affected by the supplied `flags` and additionally the encoding of float values depends on the value of `serialize_precision`.

--------------------------------

### ReflectionProperty::getType

Source: https://github.com/php/doc-en

Gets the associated type of a property. Returns a ReflectionType if the property has a type, and null otherwise.

```APIDOC
## ReflectionProperty::getType

### Description
Gets the associated type of a property.

### Method
public ReflectionType|null ReflectionProperty::getType()

### Returns
- **ReflectionType|null** - Returns a `ReflectionType` if the property has a type, and `null` otherwise.
```
