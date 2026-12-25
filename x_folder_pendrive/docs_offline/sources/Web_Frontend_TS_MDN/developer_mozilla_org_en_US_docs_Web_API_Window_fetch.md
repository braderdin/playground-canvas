# Reference: developer_mozilla_org_en_US_docs_Web_API_Window_fetch
> Source: https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch | Category: Web_Frontend_TS_MDN

Window: fetch() method - Web APIs | MDN
-  Skip to main content
-  Skip to search

# Window: fetch() method

 Baseline

Widely available

*

This feature is well established and works across many devices and browser versions. It’s been available across browsers since March 2017.

 * Some parts of this feature may have varying levels of support.
-   See full compatibility
-   Learn more

The `fetch()` method of the `Window` interface starts the process of fetching a resource from the network, returning a promise that is fulfilled once the response is available.

The promise resolves to the `Response` object representing the response to your request.

A `fetch()` promise only rejects when the request fails, for example, because of a badly-formed request URL or a network error. A `fetch()` promise does not reject if the server responds with HTTP status codes that indicate errors (`404`, `504`, etc.). Instead, a `then()` handler must check the `Response.ok` and/or `Response.status` properties.

The `fetch()` method is controlled by the `connect-src` directive of Content Security Policy rather than the directive of the resources it's retrieving.

Note: The `fetch()` method's parameters are identical to those of the `Request()` constructor.

## Syntax

js

```
fetch(resource)
fetch(resource, options)

```

### Parameters
  `resource`

This defines the resource that you wish to fetch. This can either be:
- A string or any other object with a stringifier — including a `URL` object — that provides the URL of the resource you want to fetch. The URL may be relative to the base URL, which is the document's `baseURI` in a window context, or `WorkerGlobalScope.location` in a worker context.
- A `Request` object.   `options` Optional

A `RequestInit` object containing any custom settings that you want to apply to the request.

### Return value

A `Promise` that resolves to a `Response` object.

### Exceptions
  `AbortError` `DOMException`

The request was aborted due to a call to the `AbortController` `abort()` method.  `NotAllowedError` `DOMException`

Use of the Private State Token API operations is specifically disallowed by a `private-state-token-issuance` or `private-state-token-redemption` Permissions Policy, and the `privateToken` option is specified, including a disallowed `privateToken.operation` type.  `TimeoutError` `DOMException`

The request was aborted because the timeout of a signal created using `AbortSignal.timeout()` elapsed.  `TypeError`

Can occur for the following reasons:
- The requested URL is invalid.
- The requested URL includes credentials (username and password).
- The `RequestInit` object passed as the value of `options` included properties with invalid values.
- The request is blocked, for example by a Content Security Policy or because it's mixed content.
- There is a network error (for example, because the device does not have connectivity).
- The method is `GET` or `HEAD`, and the request has a body (either the `body` option is set to a value other than `null`, or `resource` is a `Request` that has a `body`).
- The `body` option is a `ReadableStream`, and any of the following are true:
- The `duplex` option isn't set.
- The `mode` option is `no-cors`.
- The `keepalive` option is `true`.
- The stream is locked or disturbed.
- The connection to the server uses HTTP/1.x.
- The server responds with a redirect other than `303`, and the `redirect` option is `follow` (the default).
- The stream produces a chunk that isn't a `Uint8Array`.
- The stream errors while the request is being sent.
- The `privateToken` option is specified, including a `privateToken.operation` type of `send-redemption-record`, and the `privateToken.issuers` array is empty or not set, or one or more of the specified `issuers` aren't trustworthy HTTPS URLs.

## Examples

In our Fetch Request example (see Fetch Request live) we create a new `Request` object using the relevant constructor, then fetch it using a `fetch()` call. Since we are fetching an image, we run `Response.blob()` on the response to give it the proper MIME type so it will be handled properly, then create an Object URL of it and display it in an `<img>` element.

js

```
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

window
  .fetch(myRequest)
  .then((response) => {
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    return response.blob();
  })
  .then((response) => {
    myImage.src = URL.createObjectURL(response);
  });

```

In our Fetch Request with init example (see Fetch Request init live) we do the same thing except that we pass in an options object when we invoke `fetch()`. In this case, we can set a `Cache-Control` value to indicate what kind of cached responses we're okay with:

js

```
const myImage = document.querySelector("img");
const reqHeaders = new Headers();

// A cached response is okay unless it's more than a week old
reqHeaders.set("Cache-Control", "max-age=604800");

const options = {
  headers: reqHeaders,
};

// Pass init as an "options" object with our headers.
const req = new Request("flowers.jpg", options);

fetch(req).then((response) => {
  // …
});

```

You could also pass the `init` object in with the `Request` constructor to get the same effect:

js

```
const req = new Request("flowers.jpg", options);

```

You can also use an object literal as `headers` in `init`:

js

```
const options = {
  headers: {
    "Cache-Control": "max-age=60480",
  },
};

const req = new Request("flowers.jpg", options);

```

The Using fetch article provides more examples of using `fetch()`.

## Specifications

|   Specification  |
|  Fetch
# fetch-method |

## Browser compatibility

## See also

- `WorkerGlobalScope.fetch()`
- Fetch API
- ServiceWorker API
- HTTP access control (CORS)
- HTTP

##  Help improve MDN
  Was this page helpful to you?

    Yes     No    Learn how to contribute

 This page was last modified on Dec 20, 2026 by MDN contributors.

 View this page on GitHub • Report a problem with this content
