# playwright — storage_state cookies route abort expect browser context

- Category: Web_Scraping_Stealth
- Library ID: /microsoft/playwright
- Source: Context7 MCP

### Sharing cookie storage between BrowserContext and context request

Source: https://github.com/microsoft/playwright/blob/main/docs/src/api-testing-js.md

Uses `context.request` to automatically populate request headers with browser cookies and sync `Set-Cookie` response headers back into the browser context.

```javascript
test('context request will share cookie storage with its browser context', async ({
  page,
  context,
}) => {
  await context.route('https://www.github.com/', async route => {
    // Send an API request that shares cookie storage with the browser context.
    const response = await context.request.fetch(route.request());
    const responseHeaders = response.headers();

    // The response will have 'Set-Cookie' header.
    const responseCookies = new Map(responseHeaders['set-cookie']
        .split('\n')
        .map(c => c.split(';', 2)[0].split('=')));
    // The response will have 3 cookies in 'Set-Cookie' header.
    expect(responseCookies.size).toBe(3);
    const contextCookies = await context.cookies();
    // The browser context will already contain all the cookies from the API response.
    expect(new Map(contextCookies.map(({ name, value }) =>
      [name, value])
    )).toEqual(responseCookies);

    await route.fulfill({
      response,
      headers: { ...responseHeaders, foo: 'bar' },
    });
  });
  await page.goto('https://www.github.com/');
});
```

--------------------------------

### BrowserContext.route

Source: https://github.com/microsoft/playwright/blob/main/docs/src/api/class-browsercontext.md

Routing provides the capability to modify network requests that are made by any page in the browser context. Once route is enabled, every request matching the url pattern will stall unless it's continued, fulfilled or aborted.

```APIDOC
## BrowserContext.route

### Description
Routing provides the capability to modify network requests that are made by any page in the browser context. Once route is enabled, every request matching the url pattern will stall unless it's continued, fulfilled or aborted.

### Method
BrowserContext.route

### Parameters
- **url** (string|RegExp|function) - Required - URL pattern to match.
- **handler** (function) - Required - Handler function to handle the route.

### Returns
- Disposable

### Request Example
```js
const context = await browser.newContext();
await context.route('**/*.{png,jpg,jpeg}', route => route.abort());
const page = await context.newPage();
await page.goto('https://example.com');
await browser.close();
```

```java
BrowserContext context = browser.newContext();
context.route("**/*.{png,jpg,jpeg}", route -> route.abort());
Page page = context.newPage();
page.navigate("https://example.com");
browser.close();
```

```python async
context = await browser.new_context()
page = await context.new_page()
await context.route("**/*.{png,jpg,jpeg}", lambda route: route.abort())
await page.goto("https://example.com")
await browser.close()
```

```python sync
context = browser.new_context()
page = context.new_page()
context.route("**/*.{png,jpg,jpeg}", lambda route: route.abort())
page.goto("https://example.com")
browser.close()
```

```csharp
var context = await browser.NewContextAsync();
var page = await context.NewPageAsync();
await context.RouteAsync("**/*.{png,jpg,jpeg}", r => r.AbortAsync());
await page.GotoAsync("https://theverge.com");
await browser.CloseAsync();
```
```

--------------------------------

### Route.abort

Source: https://github.com/microsoft/playwright/blob/main/docs/src/api/class-route.md

Aborts the route's request. Optionally, an error code can be provided to specify the reason for aborting.

```APIDOC
## Route.abort

### Description
Aborts the route's request.

### Method
Route.abort

### Parameters
#### Arguments
- **errorCode** (string) - Optional - Optional error code. Defaults to `failed`, could be one of the following:
  * `'aborted'` - An operation was aborted (due to user action)
  * `'accessdenied'` - Permission to access a resource, other than the network, was denied
  * `'addressunreachable'` - The IP address is unreachable. This usually means that there is no route to the specified host or network.
  * `'blockedbyclient'` - The client chose to block the request.
  * `'blockedbyresponse'` - The request failed because the response was delivered along with requirements which are not met ('X-Frame-Options' and 'Content-Security-Policy' ancestor checks, for instance).
  * `'connectionaborted'` - A connection timed out as a result of not receiving an ACK for data sent.
  * `'connectionclosed'` - A connection was closed (corresponding to a TCP FIN).
  * `'connectionfailed'` - A connection attempt failed.
  * `'connectionrefused'` - A connection attempt was refused.
  * `'connectionreset'` - A connection was reset (corresponding to a TCP RST).
  * `'internetdisconnected'` - The Internet connection has been lost.
  * `'namenotresolved'` - The host name could not be resolved.
  * `'timedout'` - An operation timed out.
  * `'failed'` - A generic failure occurred.
```

--------------------------------

### class: Route > async method: Route.abort

Source: https://github.com/microsoft/playwright/blob/main/docs/src/api/class-route.md

Aborts the route's request.

--------------------------------

### BrowserContext.storageState

Source: https://github.com/microsoft/playwright/blob/main/docs/src/api/class-browsercontext.md

Returns storage state for this browser context, contains current cookies, local storage snapshot, IndexedDB snapshot, origin private file system snapshot and virtual WebAuthn credentials.

```APIDOC
## BrowserContext.storageState

### Description
Returns storage state for this browser context, contains current cookies, local storage snapshot, IndexedDB snapshot, origin private file system snapshot and virtual WebAuthn credentials.

### Method
async method

### Returns
- **StorageState** (Object)
  - **cookies** (Array<Object>)
    - **name** (string)
    - **value** (string)
    - **domain** (string)
    - **path** (string)
    - **expires** (float) - Unix time in seconds.
    - **httpOnly** (boolean)
    - **secure** (boolean)
    - **sameSite** ("Strict"|"Lax"|"None")
  - **origins** (Array<Object>)
    - **origin** (string)
    - **localStorage** (Array<Object>)
      - **name** (string)
      - **value** (string)
```
