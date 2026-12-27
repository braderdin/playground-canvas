# mdn-web-docs — localstorage sessionstorage clipboard formdata history api

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Window.sessionStorage

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/window/sessionstorage/index.md

Read-only property that returns a Storage object for accessing the current origin's session storage. Data is preserved across reloads and tab restores, but is cleared when the tab or browser window is closed.

```APIDOC
### Property
`window.sessionStorage`

### Type
`Storage` (read-only)

### Description
Accesses a session `Storage` object for the current origin. Storage is partitioned by origin and top-level browsing context (tab).

### Value
A `Storage` object which can be used to access the current origin's session storage space.

### Exceptions
- `SecurityError` (`DOMException`): Thrown if the origin is not a valid scheme/host/port tuple (e.g., `file:` or `data:` schemes) or if the request violates a policy decision (e.g., data persistence is blocked by browser settings).

### Usage Example
```js
// Save data to sessionStorage
sessionStorage.setItem("key", "value");

// Get saved data from sessionStorage
let data = sessionStorage.getItem("key");

// Remove saved data from sessionStorage
sessionStorage.removeItem("key");

// Remove all saved data from sessionStorage
sessionStorage.clear();
```
```

--------------------------------

### Read clipboard contents with ClipboardItem.types and getType()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/clipboarditem/index.md

Read all clipboard items with navigator.clipboard.read(), then iterate over each item's types and retrieve each representation with getType(). Each clipboardItem may list several MIME types in types.

```javascript
async function getClipboardContents() {
  try {
    const clipboardItems = await navigator.clipboard.read();

    for (const clipboardItem of clipboardItems) {
      const formats = {};
      for (const type of clipboardItem.types) {
        formats[type] = await clipboardItem.getType(type);
      }
      console.log(formats); // e.g. { "text/html": Blob, "text/plain": Blob }
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

--------------------------------

### window.localStorage

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/window/localstorage/index.md

Accesses a Storage object for the current Document's origin. Data stored persists across browser sessions and has no expiration time.

```APIDOC
## window.localStorage

### Description
The `localStorage` read-only property of the `Window` interface returns a `Storage` object for accessing the current origin's local storage space. Data stored in `localStorage` has no expiration time and persists across browser sessions.

### Syntax
```js
const storage = window.localStorage;
```

### Value
A `Storage` object which can be used to access the current origin's local storage space. Keys and values are stored in the UTF-16 string format.

### Exceptions
- **SecurityError** (`DOMException`): Thrown if the origin is not a valid scheme/host/port tuple (e.g., using `file:` or `data:` schemes), or if the request violates a policy decision (e.g., the browser is configured to block data persistence or cookies).

### Usage Examples

#### Adding or updating an item
```js
localStorage.setItem("myCat", "Tom");
```

#### Reading an item
```js
const cat = localStorage.getItem("myCat");
```

#### Removing an item
```js
localStorage.removeItem("myCat");
```

#### Clearing all items
```js
localStorage.clear();
```
```

--------------------------------

### Write a string to the clipboard with navigator.clipboard.writeText()

Source: https://github.com/mdn/content/blob/main/files/en-us/mozilla/add-ons/webextensions/interact_with_the_clipboard/index.md

Writes a string to the clipboard using the Clipboard API. Requires a secure context and transient activation unless the "clipboardWrite" permission is granted.

```javascript
function updateClipboard(newClip) {
  navigator.clipboard.writeText(newClip).then(
    () => {
      /* clipboard successfully set */
    },
    () => {
      /* clipboard write failed */
    },
  );
}
```

--------------------------------

### navigator.clipboard

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/navigator/clipboard/index.md

The navigator.clipboard read-only property returns a Clipboard object used to read and write the clipboard's contents. It serves as the entry point to the Clipboard API for implementing cut, copy, and paste features in web applications.

```APIDOC
## navigator.clipboard

### Description
The `clipboard` read-only property of the `Navigator` interface returns a `Clipboard` object used to read and write the clipboard's contents. It serves as the entry point to the Clipboard API.

### Value
A `Clipboard` object used to access the system clipboard.

### Example
```js
navigator.clipboard
  .readText()
  .then(
    (clipText) => (document.querySelector(".clip-text").innerText = clipText),
  );
```
```
