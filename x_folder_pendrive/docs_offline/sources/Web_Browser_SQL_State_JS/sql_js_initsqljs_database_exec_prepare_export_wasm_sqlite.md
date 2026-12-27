# sql.js — initSqlJs Database exec prepare export wasm sqlite

- Category: Web_Browser_SQL_State_JS
- Library ID: /sql-js/sql.js
- Source: Context7 MCP

### Default setup with locateFile and database operations

Source: https://github.com/sql-js/sql.js/blob/master/README.md

Default setup loads a .wasm file separately; use locateFile to point to it. The example creates a database, runs SQL, prepares statements with bound parameters, uses custom functions and aggregates, and exports the database.

```javascript
const initSqlJs = require('sql.js');
// or if you are in a browser:
// const initSqlJs = window.initSqlJs;

const SQL = await initSqlJs({
  // Required to load the wasm binary asynchronously. Of course, you can host it wherever you want
  // You can omit locateFile completely when running in node
  locateFile: file => `https://sql.js.org/dist/${file}`
});

// Create a database
const db = new SQL.Database();
// NOTE: You can also use new SQL.Database(data) where
// data is an Uint8Array representing an SQLite database file


// Execute a single SQL string that contains multiple statements
let sqlstr = "CREATE TABLE hello (a int, b char); \
INSERT INTO hello VALUES (0, 'hello'); \
INSERT INTO hello VALUES (1, 'world');";
db.run(sqlstr); // Run the query without returning anything

// Prepare an sql statement
const stmt = db.prepare("SELECT * FROM hello WHERE a=:aval AND b=:bval");

// Bind values to the parameters and fetch the results of the query
const result = stmt.getAsObject({':aval' : 1, ':bval' : 'world'});
console.log(result); // Will print {a:1, b:'world'}

// Bind other values
stmt.bind([0, 'hello']);
while (stmt.step()) console.log(stmt.get()); // Will print [0, 'hello']
// free the memory used by the statement
stmt.free();
// You can not use your statement anymore once it has been freed.
// But not freeing your statements causes memory leaks. You don't want that.

const res = db.exec("SELECT * FROM hello");
/*
[
  {columns:['a','b'], values:[[0,'hello'],[1,'world']]}
]
*/

// You can also use JavaScript functions inside your SQL code
// Create the js function you need
function add(a, b) {return a+b;}
// Specifies the SQL function's name, the number of it's arguments, and the js function to use
db.create_function("add_js", add);
// Run a query in which the function is used
db.run("INSERT INTO hello VALUES (add_js(7, 3), add_js('Hello ', 'world'));"); // Inserts 10 and 'Hello world'

// You can create custom aggregation functions, by passing a name
// and a set of functions to `db.create_aggregate`:
//
// - an `init` function. This function receives no argument and returns
//   the initial value for the state of the aggregate function.
// - a `step` function. This function takes two arguments
//    - the current state of the aggregation
//    - a new value to aggregate to the state
//  It should return a new value for the state.
// - a `finalize` function. This function receives a state object, and
//   returns the final value of the aggregate. It can be omitted, in which case
//   the final value of the state will be returned directly by the aggregate function.
//
// Here is an example aggregation function, `json_agg`, which will collect all
// input values and return them as a JSON array:
db.create_aggregate(
  "json_agg",
  {
    init: () => [],
    step: (state, val) => [...state, val],
    finalize: (state) => JSON.stringify(state),
  }
);

db.exec("SELECT json_agg(column1) FROM (VALUES ('hello'), ('world'))");
// -> The result of the query is the string '["hello","world"]'

// Export the database to an Uint8Array containing the SQLite database file
const binaryArray = db.export();
```

--------------------------------

### db.export()

Source: https://github.com/sql-js/sql.js/blob/master/README.md

Exports the database to a Uint8Array containing the SQLite database file.

```APIDOC
## db.export()

### Description
Exports the database to a Uint8Array containing the SQLite database file.

### Method
export

### Parameters
None

### Returns
- **binaryArray** (Uint8Array) - The SQLite database file as a byte array.

### Request Example
```javascript
const binaryArray = db.export();
```
```

--------------------------------

### Usage

Source: https://github.com/sql-js/sql.js/blob/master/README.md

// Export the database to an Uint8Array containing the SQLite database file
const binaryArray = db.export();

--------------------------------

### Persistent SQLite with localStorage using sql.js

Source: https://github.com/sql-js/sql.js/blob/master/examples/persistent.html

Persistent SQLite database example using sql.js. It loads the wasm file with a custom locateFile config, reads an existing database from localStorage, creates a table if none exists, inserts a timestamp, displays the count and dates, and exports the database back to localStorage. The toBinArray and toBinString helpers convert between binary strings and Uint8Array for storage.

```javascript
var baseUrl = '../dist/';
function toBinArray(str) {
  var l = str.length, arr = new Uint8Array(l);
  for (var i = 0; i < l; i++) arr[i] = str.charCodeAt(i);
  return arr;
}
function toBinString(arr) {
  var uarr = new Uint8Array(arr);
  var strings = [], chunksize = 0xffff; // There is a maximum stack size. We cannot call String.fromCharCode with as many arguments as we want
  for (var i = 0; i * chunksize < uarr.length; i++) {
    strings.push(String.fromCharCode.apply(null, uarr.subarray(i * chunksize, (i + 1) * chunksize)));
  }
  return strings.join('');
}
// Normally Sql.js tries to load sql-wasm.wasm relative to the page, not relative to the javascript
// doing the loading. So, we help it find the .wasm file with this function.
var config = { locateFile: filename => `${baseUrl}/${filename}` }
initSqlJs(config).then(function (SQL) {
  var dbstr = window.localStorage.getItem("viewcount.sqlite");
  if (dbstr) {
    var db = new SQL.Database(toBinArray(dbstr));
  } else {
    var db = new SQL.Database();
    db.run("CREATE TABLE views (date INTEGER PRIMARY KEY)");
  }
  db.run("INSERT INTO views(date) VALUES (?)", [Date.now()]);
  document.getElementById('views').textContent = db.exec("SELECT COUNT(*) FROM views")[0].values[0][0];
  var count = 0, dates = document.getElementById("dates");
  db.each("SELECT date FROM views ORDER BY date ASC", function callback(row) {
    var li = document.createElement("li");
    li.textContent = new Date(row.date);
    dates.appendChild(li);
  }, function done() {
    var dbstr = toBinString(db.export());
    window.localStorage.setItem("viewcount.sqlite", dbstr);
  } );
});
```

--------------------------------

### Initialize sql.js and run queries in the browser

Source: https://github.com/sql-js/sql.js/blob/master/examples/simple.html

This snippet shows the full browser setup for sql.js. It defines a locateFile config to load the wasm file from a custom path, then initializes the library, creates a database, runs a CREATE TABLE and INSERT, and uses a prepared statement with bound parameters. The output is logged to the JavaScript console.

```javascript
config = { locateFile: (filename, prefix) => { console.log(`prefix is : ${prefix}`); return `../dist/${filename}`; } }
// The `initSqlJs` function is globally provided by all of the main dist files if loaded in the browser.
// We must specify this locateFile function if we are loading a wasm file from anywhere other than the current html page's folder.
initSqlJs(config).then(function (SQL) {
  //Create the database
  var db = new SQL.Database();
  // Run a query without reading the results
  db.run("CREATE TABLE test (col1, col2);");
  // Insert two rows: (1,111) and (2,222)
  db.run("INSERT INTO test VALUES (?,?), (?,?)", [1, 111, 2, 222]);
  // Prepare a statement
  var stmt = db.prepare("SELECT * FROM test WHERE col1 BETWEEN $start AND $end");
  stmt.getAsObject({ $start: 1, $end: 1 }); // {col1:1, col2:111}
  // Bind new values
  stmt.bind({ $start: 1, $end: 2 });
  while (stmt.step()) {
    // var row = stmt.getAsObject();
    console.log('Here is a row: ' + JSON.stringify(row));
  }
});
```
