# mdn-web-docs — javascript error handling custom error structuredclone

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### The structured clone algorithm > Supported types > JavaScript types > Error types

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/web_workers_api/structured_clone_algorithm/index.md

For `Error` types, the error name must be one of: {{jsxref("Error")}}, {{JSxRef("EvalError")}}, {{JSxRef("RangeError")}}, {{JSxRef("ReferenceError")}}, {{JSxRef("SyntaxError")}}, {{JSxRef("TypeError")}}, {{JSxRef("URIError")}} (or will be set to "Error").

Browsers must serialize the properties `name` and `message`, and are expected to serialize other "interesting" properties of the errors such as `stack`, `cause`, etc.

{{JSxRef("AggregateError")}} support is expected to be added to the specification in [whatwg/html#5749](https://github.com/whatwg/html/pull/5749) (and is already supported in some browsers).

--------------------------------

### Deep copy

Source: https://github.com/mdn/content/blob/main/files/en-us/glossary/deep_copy/index.md

The web API {{DOMxRef("Window.structuredClone", "structuredClone()")}} also creates deep copies and has the advantage of allowing [transferable objects](/en-US/docs/Web/API/Web_Workers_API/Transferable_objects) in the source to be _transferred_ to the new copy, rather than just cloned. It also handles more data types, such as `Error`. But note that `structuredClone()` isn't a feature of the JavaScript language itself — instead it's a feature of browsers and other JavaScript hosts that implement web APIs. And calling `structuredClone()` to clone a non-serializable object will fail in the same way that calling `JSON.stringify()` to serialize it will fail.

--------------------------------

### Error > Description

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/error/index.md

`Error` is a {{Glossary("serializable object")}}, so it can be cloned with {{DOMxRef("Window.structuredClone", "structuredClone()")}} or copied between [Workers](/en-US/docs/Web/API/Worker) using {{domxref("Worker/postMessage()", "postMessage()")}}.

--------------------------------

### WorkerGlobalScope: structuredClone() method > Syntax > Exceptions

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/workerglobalscope/structuredclone/index.md

- `DataCloneError` {{domxref("DOMException")}}
  - : Thrown if any part of the input value is not serializable.

--------------------------------

### Custom error type with cause via super

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/error/index.md

Subclass `Error` and pass the `options` parameter to `super()` to install the `cause` property on the new error instance.

```javascript
class MyError extends Error {
  constructor(message, options) {
    // Need to pass `options` as the second parameter to install the "cause" property.
    super(message, options);
  }
}

console.log(new MyError("test", { cause: new Error("cause") }).cause);
// Error: cause
```
