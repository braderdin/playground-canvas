# axios — create interceptors timeout AbortController retry headers

- Category: Modern_Web_JS_Runners
- Library ID: /axios/axios
- Source: Context7 MCP

### Combine retry handling with AbortController cancellation

Source: https://github.com/axios/axios/blob/v1.x/docs/pages/advanced/retry.md

Passes an AbortSignal to the request config to allow aborting in-flight requests or pending retry delays, catching cancellations with `axios.isCancel`.

```javascript
const controller = new AbortController();

try {
  await api.get("/api/data", { signal: controller.signal });
} catch (error) {
  if (axios.isCancel(error)) {
    console.log("Request aborted by user");
  }
}

// Cancel the request (and any pending retry delay) from elsewhere:
controller.abort();
```

--------------------------------

### Set headers inside a request interceptor with AxiosHeaders

Source: https://github.com/axios/axios/blob/v1.x/README.md

Use request.headers.set to set individual headers, multiple headers, or disable a header like User-Agent. Direct property assignment is deprecated.

```ts
axios.interceptors.request.use((request: InternalAxiosRequestConfig) => {
  request.headers.set('My-header', 'value');

  request.headers.set({
    'My-set-header1': 'my-set-value1',
    'My-set-header2': 'my-set-value2',
  });

  request.headers.set('User-Agent', false); // prevent Axios from setting this header later

  request.headers.setContentType('text/plain');

  request.headers['My-set-header2'] = 'newValue'; // direct access is deprecated

  return request;
});
```

--------------------------------

### Configure retry interceptor with exponential backoff

Source: https://github.com/axios/axios/blob/v1.x/MIGRATION_GUIDE.md

Creates a response interceptor that retries failed requests containing a `retry: true` configuration flag up to a specified maximum number of attempts with exponential delay.

```javascript
// Retry interceptor for 1.x
function createRetryInterceptor(maxRetries = 3, retryDelay = 1000) {
  return axios.interceptors.response.use(
    response => response,
    async error => {
      const config = error.config;
      
      if (!config || !config.retry) {
        return Promise.reject(error);
      }
      
      config.__retryCount = config.__retryCount || 0;
      
      if (config.__retryCount >= maxRetries) {
        return Promise.reject(error);
      }
      
      config.__retryCount += 1;
      
      // Exponential backoff
      const delay = retryDelay * Math.pow(2, config.__retryCount - 1);
      await new Promise(resolve => setTimeout(resolve, delay));
      
      return axios(config);
    }
  );
}

// Usage
const api = axios.create();
createRetryInterceptor(3, 1000);

// Make request with retry
api.get('/api/data', { retry: true });
```

--------------------------------

### Cancel requests using AbortController signal

Source: https://github.com/axios/axios/blob/v1.x/docs/pages/advanced/cancellation.md

Create an instance of AbortController and pass its signal property to the request options. Call controller.abort() to cancel the pending request.

```js
const controller = new AbortController();

axios
  .get('/foo/bar', {
    signal: controller.signal,
  })
  .then(function (response) {
    //...
  });
// cancel the request
controller.abort();
```

--------------------------------

### Implement basic retry with a response interceptor

Source: https://github.com/axios/axios/blob/v1.x/docs/pages/advanced/retry.md

Retries requests up to MAX_RETRIES times when encountering network failures or 5xx server status codes.

```javascript
import axios from "axios";

const api = axios.create({ baseURL: "https://api.example.com" });

const MAX_RETRIES = 3;

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const config = error.config;

    // Only retry on network errors or 5xx server errors
    const shouldRetry =
      !error.response || (error.response.status >= 500 && error.response.status < 600);

    if (!shouldRetry) {
      return Promise.reject(error);
    }

    config._retryCount = config._retryCount ?? 0;

    if (config._retryCount >= MAX_RETRIES) {
      return Promise.reject(error);
    }

    config._retryCount += 1;
    return api(config);
  }
);
```
