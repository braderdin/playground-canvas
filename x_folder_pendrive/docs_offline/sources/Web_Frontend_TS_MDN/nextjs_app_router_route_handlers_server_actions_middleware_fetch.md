# nextjs — app router route handlers server actions middleware fetch

- Category: Web_Frontend_TS_MDN
- Library ID: /websites/nextjs
- Source: Context7 MCP

### Dynamic GET Route Handler with generateStaticParams in TypeScript

Source: https://nextjs.org/docs/app/api-reference/file-conventions/dynamic-routes

Use generateStaticParams with dynamic Route Handlers to statically generate API responses at build time. Route handlers for all blog post IDs returned by generateStaticParams will be statically generated at build time; requests to other IDs will be handled dynamically at request time.

```ts
export async function generateStaticParams() {
  const posts: { id: number }[] = await fetch(
    'https://api.vercel.app/blog'
  ).then((res) => res.json())

  return posts.map((post) => ({
    id: `${post.id}`,
  }))
}

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/posts/[id]'>
) {
  const { id } = await params
  const res = await fetch(`https://api.vercel.app/blog/${id}`)

  if (!res.ok) {
    return Response.json({ error: 'Post not found' }, { status: 404 })
  }

  const post = await res.json()
  return Response.json(post)
}
```

--------------------------------

### Define a GET Route Handler in TypeScript

Source: https://nextjs.org/docs/app/getting-started/route-handlers

Create a route handler in a route.ts file inside the app directory. The file must export a function named after the HTTP method, such as GET.

```TypeScript
export async function GET(request: Request) {}
```

--------------------------------

### Create a GET Route Handler in TypeScript

Source: https://nextjs.org/docs/app/guides/backend-for-frontend

Use the route.ts file convention to handle GET requests at /api. The handler receives a Request object.

```TypeScript
export function GET(request: Request) {}
```

--------------------------------

### During development > Data fetching and caching

Source: https://nextjs.org/docs/app/guides/production-checklist

- **[Server Components](/docs/app/getting-started/fetching-data):** Leverage the benefits of fetching data on the server using Server Components.
- **[Route Handlers](/docs/app/api-reference/file-conventions/route):** Use Route Handlers to access your backend resources from Client Components. But do not call Route Handlers from Server Components to avoid an additional server request.
- **[Streaming](/docs/app/api-reference/file-conventions/loading):** Use Loading UI and React Suspense to progressively send UI from the server to the client, and prevent the whole route from blocking while data is being fetched.
- **[Parallel Data Fetching](/docs/app/getting-started/fetching-data#parallel-data-fetching):** Reduce network waterfalls by fetching data in parallel, where appropriate.
- **[Data Caching](/docs/app/getting-started/caching):** Verify whether your data requests are being cached or not, and opt into caching, where appropriate. Ensure requests that don't use `fetch` are [cached](/docs/app/api-reference/functions/unstable_cache).
- **[Static Images](/docs/app/api-reference/file-conventions/public-folder):** Use the `public` directory to automatically cache your application's static assets, e.g. images.

--------------------------------

### Fetch data with caching options in App Router

Source: https://nextjs.org/docs/app/guides/migrating/app-router-migration

Use in an async Server Component to fetch data with different caching strategies. `cache: 'force-cache'` opts into the Data Cache (similar to `getStaticProps`), `cache: 'no-store'` opts out (similar to `getServerSideProps`), and `next: { revalidate: 10 }` revalidates at most every 10 seconds.

```tsx
export default async function Page() {
  // Opt into the Next.js Data Cache for this request.
  // The cached response can be reused across requests and revalidated on demand.
  // Similar to `getStaticProps`.
  const cachedData = await fetch('https://...', { cache: 'force-cache' })

  // Opt out of caching for this request.
  // Next.js fetches this from the data source on every request.
  // This is the default fetch behavior.
  // Similar to `getServerSideProps`.
  const uncachedData = await fetch('https://...', { cache: 'no-store' })

  // Cache this request, but revalidate it at most every 10 seconds.
  // Similar to `getStaticProps` with the `revalidate` option.
  const revalidatedData = await fetch('https://...', {
    next: { revalidate: 10 },
  })

  return <div>...</div>
}
```

```jsx
export default async function Page() {
  // Opt into the Next.js Data Cache for this request.
  // The cached response can be reused across requests and revalidated on demand.
  // Similar to `getStaticProps`.
  const cachedData = await fetch('https://...', { cache: 'force-cache' })

  // Opt out of caching for this request.
  // Next.js fetches this from the data source on every request.
  // This is the default fetch behavior.
  // Similar to `getServerSideProps`.
  const uncachedData = await fetch('https://...', { cache: 'no-store' })

  // Cache this request, but revalidate it at most every 10 seconds.
  // Similar to `getStaticProps` with the `revalidate` option.
  const revalidatedData = await fetch('https://...', {
    next: { revalidate: 10 },
  })

  return <div>...</div>
}
```
