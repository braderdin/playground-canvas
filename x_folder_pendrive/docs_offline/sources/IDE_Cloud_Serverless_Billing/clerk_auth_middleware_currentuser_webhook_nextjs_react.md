# clerk — auth middleware currentUser webhook nextjs react

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /clerk/clerk-docs
- Source: Context7 MCP

### Configure Clerk Middleware for webhook routes in proxy.tsx

Source: https://github.com/clerk/clerk-docs/blob/main/docs/guides/development/webhooks/debugging.mdx

Ensures webhook routes remain public and accessible to external webhook events by not protecting `/api/webhooks/(.*)` in Middleware.

```tsx
import { clerkMiddleware } from '@clerk/nextjs/server'

// Make sure that the `/api/webhooks/(.*)` route is not protected here
export default clerkMiddleware()

export const config = {
  matcher: [
    // Skip Next.js internals and all static files, unless found in search params
    '/((?!_next|[^?]*\\.(?:html?|css|js(?!on)|jpe?g|webp|png|gif|svg|ttf|woff2?|ico|csv|docx?|xlsx?|zip|webmanifest)).*)',
    // Always run for API routes
    '/(api|trpc)(.*)',
    // Always run for Clerk-specific frontend API routes
    '/__clerk/(.*)',
  ],
}
```

--------------------------------

### currentUser()

Source: https://github.com/clerk/clerk-docs/blob/main/docs/reference/nextjs/app-router/current-user.mdx

The currentUser() helper returns the Backend User object of the currently active user. It can be used in Server Components, Route Handlers, and Server Actions. In Server Components, it must be called inside a <Suspense> boundary when Cache Components is enabled.

```APIDOC
## currentUser()

### Description
The `currentUser()` helper returns the `Backend User` object of the currently active user. It can be used in Server Components, Route Handlers, and Server Actions. In Server Components, it must be called inside a `<Suspense>` boundary when Cache Components is enabled, which is the default for new Next.js apps.

### Method
Helper function

### Endpoint
`currentUser()`

### Parameters
None

### Returns
- **Backend User** (object) - The Backend User object of the currently active user, or `null` if no user is signed in.

### Usage Notes
- Under the hood, this helper calls `fetch()`, so it is automatically deduped per request.
- It uses the `GET /v1/users/{user_id}` endpoint.
- It counts toward the Backend API request rate limit.
- For optimal performance and to avoid rate limiting, it's recommended to use the `useUser()` hook on the client-side when possible. Only use `currentUser()` when you specifically need user data in a server context.

### Example
```tsx
import { currentUser } from '@clerk/nextjs/server'
import { Suspense } from 'react'

export default function Page() {
  return (
    <Suspense>
      <Greeting />
    </Suspense>
  )
}

async function Greeting() {
  const user = await currentUser()

  if (!user) return <div>Not signed in</div>

  return <div>Hello {user?.firstName}</div>
}
```
```

--------------------------------

### `currentUser()`

Source: https://github.com/clerk/clerk-docs/blob/main/docs/reference/nextjs/app-router/current-user.mdx

The `currentUser()` helper returns the [`Backend User`](/docs/reference/backend/types/backend-user) object of the currently active user. It can be used in Server Components, Route Handlers, and Server Actions. In Server Components, it must be called inside a [`<Suspense>`](https://react.dev/reference/react/Suspense) boundary when [Cache Components](/docs/guides/development/rendering-modes#read-auth-data-inside-suspense) is enabled, which is the default for new Next.js apps.

--------------------------------

### Use currentUser() in a Server Component with Suspense

Source: https://github.com/clerk/clerk-docs/blob/main/docs/reference/nextjs/app-router/current-user.mdx

Access the current user's Backend User object in a Server Component. Must be called inside a <Suspense> boundary when Cache Components is enabled (default for new Next.js apps). Returns null if not signed in.

```tsx
import { currentUser } from '@clerk/nextjs/server'
import { Suspense } from 'react'

export default function Page() {
  return (
    <Suspense>
      <Greeting />
    </Suspense>
  )
}

async function Greeting() {
  const user = await currentUser()

  if (!user) return <div>Not signed in</div>

  return <div>Hello {user?.firstName}</div>
}
```

--------------------------------

### Retrieve current user in app/page.tsx with currentUser

Source: https://github.com/clerk/clerk-docs/blob/main/clerk-typedoc/nextjs/current-user.mdx

Fetch the currently active Backend User object in a Next.js Server Component. Returns null if the user is not signed in.

```tsx
import { currentUser } from "@clerk/nextjs/server";

export default async function Page() {
  const user = await currentUser();

  if (!user) return <div>Not signed in</div>;

  return <div>Hello {user?.firstName}</div>;
}
```
