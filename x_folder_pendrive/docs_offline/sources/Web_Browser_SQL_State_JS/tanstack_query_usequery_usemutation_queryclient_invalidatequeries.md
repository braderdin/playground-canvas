# tanstack-query — useQuery useMutation QueryClient invalidateQueries

- Category: Web_Browser_SQL_State_JS
- Library ID: /tanstack/query
- Source: Context7 MCP

### Set up QueryClientProvider with useQuery, useMutation, and invalidateQueries

Source: https://github.com/tanstack/query/blob/main/docs/framework/react/quick-start.md

Illustrates the three core React Query concepts: queries, mutations, and query invalidation. The mutation's onSuccess invalidates the ['todos'] query to refetch it; getTodos and postTodo are imported from '../my-api'.

```tsx
import {
  useQuery,
  useMutation,
  useQueryClient,
  QueryClient,
  QueryClientProvider,
} from '@tanstack/react-query'
import { createRoot } from 'react-dom/client'
import { getTodos, postTodo } from '../my-api'

// Create a client
const queryClient = new QueryClient()

function App() {
  return (
    // Provide the client to your App
    <QueryClientProvider client={queryClient}>
      <Todos />
    </QueryClientProvider>
  )
}

function Todos() {
  // Access the client
  const queryClient = useQueryClient()

  // Queries
  const query = useQuery({ queryKey: ['todos'], queryFn: getTodos })

  // Mutations
  const mutation = useMutation({
    mutationFn: postTodo,
    onSuccess: () => {
      // Invalidate and refetch
      queryClient.invalidateQueries({ queryKey: ['todos'] })
    },
  })

  return (
    <div>
      <ul>
        {query.data?.map((todo) => (
          <li key={todo.id}>{todo.title}</li>
        ))}
      </ul>

      <button
        onClick={() => {
          mutation.mutate({
            id: Date.now(),
            title: 'Do Laundry',
          })
        }}
      >
        Add Todo
      </button>
    </div>
  )
}

createRoot(document.getElementById('root')).render(<App />)
```

--------------------------------

### invalidateQueries

Source: https://github.com/tanstack/query/blob/main/docs/framework/svelte/reference/classes/QueryClient.md

Marks queries matching the given filters as invalidated. Unlike removeQueries, invalidated queries stay in the cache. Unless filters.refetchType is 'none', matching queries are then refetched via refetchQueries, using filters.refetchType if set, otherwise filters.type, otherwise 'active'.

```APIDOC
## invalidateQueries

### Description
Marks queries matching the given filters as invalidated. Unlike removeQueries, invalidated queries stay in the cache. Unless filters.refetchType is 'none', matching queries are then refetched via refetchQueries, using filters.refetchType if set, otherwise filters.type, otherwise 'active'.

### Method
invalidateQueries

### Parameters
#### Type Parameters
- **TTaggedQueryKey** (readonly unknown[]) - Optional - The type of the query key.

#### Parameters
- **filters** (InvalidateQueryFilters<TTaggedQueryKey>) - Optional - The filters that select which queries to invalidate, plus refetchType to control which of them to refetch afterwards. Without filters, every query is invalidated.
- **options** (InvalidateOptions) - Optional - Passed to refetchQueries, e.g. cancelRefetch and throwOnError.

### Returns
Promise<void> - A promise that resolves once the refetch settles, or immediately if refetchType is 'none'.

### Example
```ts
await queryClient.invalidateQueries({ queryKey: ['posts'], refetchType: 'active' })
```
```

--------------------------------

### Invalidate queries on mutation success with invalidateQueries

Source: https://github.com/tanstack/query/blob/main/docs/framework/react/guides/invalidations-from-mutations.md

Uses the onSuccess callback and queryClient.invalidateQueries to invalidate single or multiple queries when a mutation succeeds. Returning a Promise ensures data updates before the mutation completes (isPending remains true until onSuccess resolves).

```tsx
import { useMutation, useQueryClient } from '@tanstack/react-query'

const queryClient = useQueryClient()

// When this mutation succeeds, invalidate any queries with the `todos` or `reminders` query key
const mutation = useMutation({
  mutationFn: addTodo,
  onSuccess: async () => {
    // If you're invalidating a single query
    await queryClient.invalidateQueries({ queryKey: ['todos'] })

    // If you're invalidating multiple queries
    await Promise.all([
      queryClient.invalidateQueries({ queryKey: ['todos'] }),
      queryClient.invalidateQueries({ queryKey: ['reminders'] }),
    ])
  },
})
```

--------------------------------

### Set up QueryClientProvider with useQuery and useMutation in Preact

Source: https://github.com/tanstack/query/blob/main/docs/framework/preact/quick-start.md

Creates a QueryClient and provides it to the app via QueryClientProvider. Uses useQuery to fetch todos and useMutation to add a todo, invalidating the ['todos'] query on success.

```tsx
import {
  useQuery,
  useMutation,
  useQueryClient,
  QueryClient,
  QueryClientProvider,
} from '@tanstack/preact-query'
import { render } from 'preact'
import { getTodos, postTodo } from '../my-api'

// Create a client
const queryClient = new QueryClient()

function App() {
  return (
    // Provide the client to your App
    <QueryClientProvider client={queryClient}>
      <Todos />
    </QueryClientProvider>
  )
}

function Todos() {
  // Access the client
  const queryClient = useQueryClient()

  // Queries
  const query = useQuery({ queryKey: ['todos'], queryFn: getTodos })

  // Mutations
  const mutation = useMutation({
    mutationFn: postTodo,
    onSuccess: () => {
      // Invalidate and refetch
      queryClient.invalidateQueries({ queryKey: ['todos'] })
    },
  })

  return (
    <div>
      <ul>
        {query.data?.map((todo) => (
          <li key={todo.id}>{todo.title}</li>
        ))}
      </ul>

      <button
        onClick={() => {
          mutation.mutate({
            id: Date.now(),
            title: 'Do Laundry',
          })
        }}
      >
        Add Todo
      </button>
    </div>
  )
}

render(<App />, document.getElementById('root'))
```

--------------------------------

### Query Invalidation

Source: https://github.com/tanstack/query/blob/main/docs/framework/react/guides/query-invalidation.md

Waiting for queries to become stale before they are fetched again doesn't always work, especially when you know for a fact that a query's data is out of date because of something the user has done. For that purpose, the `QueryClient` has an `invalidateQueries` method that lets you intelligently mark queries as stale and potentially refetch them too!

> Note: Where other libraries that use normalized caches would attempt to update local queries with the new data either imperatively or via schema inference, TanStack Query gives you the tools to avoid the manual labor that comes with maintaining normalized caches and instead prescribes **targeted invalidation, background-refetching and ultimately atomic updates**.

When a query is invalidated with `invalidateQueries`, two things happen:

- It is marked as stale. This stale state overrides any `staleTime` configurations being used in `useQuery` or related hooks
- If the query is currently being rendered via `useQuery` or related hooks, it will also be refetched in the background
