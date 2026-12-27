# nuxt — app pages composables server api routes useFetch

- Category: IDE_Web_Editor_Desktop
- Library ID: /nuxt/nuxt
- Source: Context7 MCP

### Call the API route from a page with useFetch (app/pages/index.vue)

Source: https://github.com/nuxt/nuxt/blob/main/docs/1.getting-started/15.server.md

Fetches the /api/hello route from a Vue component and displays the returned data. Use this to consume server routes in your pages or components.

```Vue
<script setup lang="ts">
const { data } = await useFetch('/api/hello')
</script>

<template>
  <pre>{{ data }}</pre>
</template>
```

--------------------------------

### useFetch

Source: https://github.com/nuxt/nuxt/blob/main/docs/4.api/2.composables/use-fetch.md

Fetch data from an API endpoint with an SSR-friendly composable. It wraps useAsyncData and $fetch, automatically generates a key, provides type hints, and infers API response type. It returns reactive composables and handles adding responses to the Nuxt payload.

```APIDOC
## useFetch

### Description
Fetch data from an API endpoint with an SSR-friendly composable. It wraps useAsyncData and $fetch, automatically generates a key, provides type hints, and infers API response type. It returns reactive composables and handles adding responses to the Nuxt payload.

### Usage
```vue [app/pages/modules.vue]
<script setup lang="ts">
const { data, status, error, refresh, clear } = await useFetch('/api/modules', {
  pick: ['title'],
})
</script>
```

### Query Option
Using the `query` option, you can add search parameters to your query. It works as the `query` option of `$fetch`.

```ts [app/pages/index.vue]
const param1 = ref('value1')
const { data, status, error, refresh } = await useFetch('/api/modules', {
  query: { param1, param2: 'value2' },
})
```

The above example results in `https://api.nuxt.com/modules?param1=value1&param2=value2`.

### Interceptors
You can also use interceptors:

```ts [app/pages/index.vue]
const { data, status, error, refresh, clear } = await useFetch('/api/auth/login', {
  onRequest ({ request, options }) {
    // Set the request headers
    options.headers.set('Authorization', '...')
  },
  onRequestError ({ request, options, error }) {
    // Handle the request errors
  },
  onResponse ({ request, response, options }) {
    // Process the response data
    localStorage.setItem('token', response._data.token)
  },
  onResponseError ({ request, response, options }) {
    // Handle the response errors
  },
})
```
```

--------------------------------

### Access route params with useRoute in a page component

Source: https://github.com/nuxt/nuxt/blob/main/docs/4.api/2.composables/use-route.md

Use the useRoute composable to access the current route's dynamic parameters, such as slug, and pass them to useFetch for an API call. The route is updated only after page content changes, ensuring synchronization.

```html
<script setup lang="ts">
const route = useRoute()
const { data: mountain } = await useFetch(`/api/mountains/${route.params.slug}`)
</script>

<template>
  <div>
    <h1>{{ mountain.title }}</h1>
    <p>{{ mountain.description }}</p>
  </div>
</template>
```

--------------------------------

### useFetch

Source: https://github.com/nuxt/nuxt/blob/main/docs/4.api/2.composables/use-fetch.md

The useFetch composable is used to fetch data from a URL or request, with support for reactivity and various options. It accepts a URL or request and an options object for configuration.

```APIDOC
## useFetch

### Description
Fetches data from a URL or request with support for reactivity and configuration options.

### Parameters
- `URL` (`string | Request | Ref<string | Request> | () => string | Request`): The URL or request to fetch. Can be a string, a Request object, a Vue ref, or a function returning a string/Request. Supports reactivity for dynamic endpoints.
- `options` (object): Configuration for the fetch request. Accepts every `$fetch` option, such as `retry`, `responseType` or the interceptors, as well as `AsyncDataOptions`. All options can be a static value, a `ref`, or a computed value.

#### Options
- `key` (`MaybeRefOrGetter<string>`, default: auto-gen) - Unique key for de-duplication. If not provided, generated from the URL, options and call site location in the source code.
- `method` (`MaybeRefOrGetter<string>`, default: `'GET'`) - HTTP request method.
- `query` (`MaybeRefOrGetter<SearchParams>`) - Query/search params to append to the URL.
- `body` (`MaybeRefOrGetter<RequestInit['body'] | Record<string, any>>`) - Request body. Objects are automatically stringified.
- `headers` (`MaybeRefOrGetter<Record<string, string> | [key, value][] | Headers>`) - Request headers.
- `baseURL` (`MaybeRefOrGetter<string>`) - Base URL for the request.
- `cache` (`false | string`) - Cache control. Boolean disables cache, or use Fetch API values: `default`, `no-store`, etc.
- `server` (`boolean`, default: `true`) - Whether to fetch on the server.
```

--------------------------------

### useFetch with server API to proxy client headers

Source: https://github.com/nuxt/nuxt/blob/main/docs/1.getting-started/12.data-fetching.md

When calling useFetch on the server, Nuxt uses useRequestFetch to proxy client headers and cookies (excluding headers like host). This example pairs a Vue component with a server API endpoint that parses cookies.

```vue
<script setup lang="ts">
const { data } = await useFetch('/api/echo')
</script>
```

```ts
import { defineEventHandler, parseCookies } from 'nuxt/server'

export default defineEventHandler(event => parseCookies(event))
```
