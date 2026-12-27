# mdn-web-docs — javascript es modules import export promise allsettled async iterator

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Promise.allSettled(iterable)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/promise/allsettled/index.md

The Promise.allSettled() static method takes an iterable of promises as input and returns a single Promise. The returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

```APIDOC
## Promise.allSettled(iterable)

### Description
The `Promise.allSettled()` static method takes an iterable of promises as input and returns a single `Promise`. This returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

### Method
Static method

### Syntax
```js
Promise.allSettled(iterable)
```

### Parameters
- **iterable** (iterable) - Required - An iterable (such as an `Array`) of promises. These values are awaited, so other thenables are also resolved, while non-thenables are returned as-is.

### Return value
A `Promise` that is:
- **Already fulfilled**, if the `iterable` passed is empty.
- **Asynchronously fulfilled**, when all promises in the given `iterable` have settled (either fulfilled or rejected). The fulfillment value is an array of objects, each describing the outcome of one promise in the `iterable`, in the order of the promises passed, regardless of completion order. Each outcome object has the following properties:
  - `status` (string) - Either `"fulfilled"` or `"rejected"`, indicating the eventual state of the promise.
  - `value` (any) - Only present if `status` is `"fulfilled"`. The value that the promise was fulfilled with.
  - `reason` (any) - Only present if `status` is `"rejected"`. The reason that the promise was rejected with.

If the `iterable` passed is non-empty but contains no pending promises, the returned promise is still asynchronously (instead of synchronously) fulfilled.

### Example
```js
Promise.allSettled([
  Promise.resolve(33),
  new Promise((resolve) => setTimeout(() => resolve(66), 0)),
  99,
  Promise.reject(new Error("an error")),
]).then((values) => console.log(values));

// [
//   { status: 'fulfilled', value: 33 },
//   { status: 'fulfilled', value: 66 },
//   { status: 'fulfilled', value: 99 },
//   { status: 'rejected', reason: Error: an error }
// ]
```
```

--------------------------------

### Promise.allSettled()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/promise/index.md

Takes an iterable of promises as input and returns a single Promise. This returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

```APIDOC
## Promise.allSettled()

### Description
Takes an iterable of promises as input and returns a single `Promise`. This returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

### Method
Static method

### Endpoint
`Promise.allSettled(iterable)`

### Parameters
- **iterable** (iterable) - Required - An iterable of promises.

### Response
Returns a `Promise` that fulfills with an array of objects describing the outcome of each promise.
```

--------------------------------

### Promise.allSettled()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/promise/allsettled/index.md

The **`Promise.allSettled()`** static method takes an iterable of promises as input and returns a single {{jsxref("Promise")}}. This returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

--------------------------------

### export

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/statements/export/index.md

The **`export`** declaration is used to export values from a JavaScript module. Exported values can then be imported into other programs with the {{jsxref("Statements/import", "import")}} declaration or [dynamic import](/en-US/docs/Web/JavaScript/Reference/Operators/import). The value of an imported binding is subject to change in the module that exports it — when a module updates the value of a binding that it exports, the update will be visible in its imported value.

--------------------------------

### Dynamically import a module with import()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/modules/index.md

Use the import() operator with a module path to load a module on demand. It returns a Promise that fulfills with a module namespace object containing the module's exports.

```javascript
import("./modules/myModule.js").then((module) => {
  // Do something with the module.
});
```
