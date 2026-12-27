# mdn-web-docs — indexeddb open objectstore transaction cursor offline

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Iterate through records and access cursor value in IndexedDB

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/idbcursorwithvalue/value/index.md

Opens a cursor on an object store to iterate over records without filtering by key, accessing properties directly from cursor.value on each iteration.

```javascript
function displayData() {
  const transaction = db.transaction(["rushAlbumList"], "readonly");
  const objectStore = transaction.objectStore("rushAlbumList");

  objectStore.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const listItem = document.createElement("li");
      listItem.textContent = `${cursor.value.albumTitle}, ${cursor.value.year}`;
      list.appendChild(listItem);

      console.log(cursor.value);
      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

--------------------------------

### Open an IndexedDB cursor to iterate through records

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/indexeddb_api/checking_when_a_deadline_is_due/index.md

Opens a readwrite transaction and cursor on the toDoList object store to inspect each stored task. Uses cursor.continue() to move to the next item in the store.

```javascript
function checkDeadlines() {
  // ...
  const objectStore = db
    .transaction(["toDoList"], "readwrite")
    .objectStore("toDoList");

  objectStore.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    let monthNumber;

    if (!cursor) return;
    // ...
    cursor.continue();
  };
}
```

--------------------------------

### Iterate through object store keys with openKeyCursor

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/idbobjectstore/openkeycursor/index.md

Creates a readonly transaction, accesses an object store, and iterates through its record keys using a cursor. Note that cursor.key holds the record key, but cursor.value is unavailable.

```javascript
const transaction = db.transaction("name", "readonly");
const objectStore = transaction.objectStore("name");
const request = objectStore.openKeyCursor();
request.onsuccess = (event) => {
  const cursor = event.target.result;
  if (cursor) {
    // cursor.key contains the key of the current record being iterated through
    // note that there is no cursor.value, unlike for openCursor
    // this is where you'd do something with the result
    cursor.continue();
  } else {
    // no more results
  }
};
```

--------------------------------

### Iterating through an object store and logging cursor.key

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/idbcursor/key/index.md

Opens a cursor on an object store within a read-only transaction, iterates through all records, creates list elements from record values, and logs each cursor.key to the console.

```javascript
function displayData() {
  const transaction = db.transaction(["rushAlbumList"], "readonly");
  const objectStore = transaction.objectStore("rushAlbumList");

  objectStore.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const listItem = document.createElement("li");
      listItem.textContent = `${cursor.value.albumTitle}, ${cursor.value.year}`;
      list.appendChild(listItem);

      console.log(cursor.key);
      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

--------------------------------

### Examples

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/idbcursor/index.md

In this simple fragment we create a transaction, retrieve an object store, then use a cursor to iterate through all the records in the object store. The cursor does not require us to select the data based on a key; we can just grab all of it. Also note that in each iteration of the loop, you can grab data from the current record under the cursor object using `cursor.value.foo`. For a complete working example, see our [IDBCursor example](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbcursor) ([view example live](https://mdn.github.io/dom-examples/indexeddb-examples/idbcursor/).)
