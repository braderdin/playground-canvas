# mdn-web-docs — javascript promises async await try catch error handling fetch

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Fetch data using async/await with try...catch

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/async_js/promises/index.md

Pauses execution at `await` calls until promises settle, returning the fulfilled value or throwing an error caught by the `try...catch` block.

```javascript
async function fetchProducts() {
  try {
    // after this line, our function will wait for the `fetch()` call to be settled
    // the `fetch()` call will either return a Response or throw an error
    const response = await fetch(
      "https://mdn.github.io/learning-area/javascript/apis/fetching-data/can-store/products.json",
    );
    if (!response.ok) {
      throw new Error(`HTTP error: ${response.status}`);
    }
    // after this line, our function will wait for the `response.json()` call to be settled
    // the `response.json()` call will either return the parsed JSON object or throw an error
    const data = await response.json();
    console.log(data[0].name);
  } catch (error) {
    console.error(`Could not get products: ${error}`);
  }
}

fetchProducts();
```

--------------------------------

### Fetch and parse JSON data

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/fetch_api/using_fetch/index.md

A minimal fetch() example that retrieves JSON from a URL, checks response.ok and throws on error status, then reads the body as JSON with response.json() and logs the result.

```javascript
async function getData() {
  const url = "https://example.org/products.json";
  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Response status: ${response.status}`);
    }

    const result = await response.json();
    console.log(result);
  } catch (error) {
    console.error(error.message);
  }
}
```

--------------------------------

### async and await

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/async_js/promises/index.md

The {{jsxref("Statements/async_function", "async")}} keyword gives you a simpler way to work with asynchronous promise-based code. Adding `async` at the start of a function makes it an async function:

Inside an async function, you can use the `await` keyword before a call to a function that returns a promise. This makes the code wait at that point until the promise is settled, at which point the fulfilled value of the promise is treated as a return value, or the rejected value is thrown.

This enables you to write code that uses asynchronous functions but looks like synchronous code. For example, we could use it to rewrite our fetch example:

Here, we are calling `await fetch()`, and instead of getting a `Promise`, our caller gets back a fully complete `Response` object, just as if `fetch()` were a synchronous function!

We can even use a `try...catch` block for error handling, exactly as we would if the code were synchronous.

--------------------------------

### Handle fetch errors with Promise.prototype.catch()

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/async_js/promises/index.md

Appends catch() to the end of a fetch promise chain to handle any failure or error thrown during the asynchronous operations. The example demonstrates an intentional failure triggered by a malformed URL scheme.

```javascript
const fetchPromise = fetch(
  "bad-scheme://mdn.github.io/learning-area/javascript/apis/fetching-data/can-store/products.json",
);

fetchPromise
  .then((response) => {
    if (!response.ok) {
      throw new Error(`HTTP error: ${response.status}`);
    }
    return response.json();
  })
  .then((data) => {
    console.log(data[0].name);
  })
  .catch((error) => {
    console.error(`Could not get products: ${error}`);
  });
```

--------------------------------

### Using async/await with try...catch for sequential promise handling

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/server-side/express_nodejs/mongoose/index.md

Use this pattern when you need to run asynchronous methods in sequence and handle errors. The async function pauses at each await until the promise settles; the catch block runs if any awaited promise is rejected. Calling the function without await does not catch rejections in the caller.

```javascript
async function myFunction() {
  try {
    // …
    await someObject.methodThatReturnsPromise();
    // …
    await functionThatReturnsPromise();
    // …
  } catch (e) {
    // error handling code
  }
}

myFunction();
```
