# fuse.js — Fuse search keys threshold fuzzy javascript

- Category: Web_Browser_SQL_State_JS
- Library ID: /krisk/fuse
- Source: Context7 MCP

### Fuse.js basic search setup

Source: https://github.com/krisk/fuse/blob/main/docs/articles/vs-semantic-search.md

Initializes Fuse.js with a product list, searches with a typo-tolerant threshold, and returns matching items. Runs entirely in the browser with zero latency and no dependencies.

```javascript
import Fuse from 'fuse.js'

const products = [
  { name: 'MacBook Pro 16"', sku: 'MBP16', category: 'Laptops' },
  { name: 'Magic Keyboard', sku: 'MK', category: 'Accessories' },
  { name: 'Mac Mini M4', sku: 'MM4', category: 'Desktops' },
  // ... hundreds or thousands of items
]

const fuse = new Fuse(products, {
  keys: ['name', 'sku', 'category'],
  threshold: 0.4
})

// Typo-tolerant, instant, runs in the browser
fuse.search('mackbook')
// [{ item: { name: 'MacBook Pro 16"', ... }, ... }]
```

--------------------------------

### Initialize and use Fuse.js

Source: https://github.com/krisk/fuse/blob/main/docs/articles/vs-semantic-search.md

Basic implementation showing how to import Fuse, initialize it with data and configuration keys, and perform a search.

```js
import Fuse from 'fuse.js'

const fuse = new Fuse(yourData, {
  keys: ['name', 'description'],
  threshold: 0.4
})

const results = fuse.search('query')
```

--------------------------------

### Getting started

Source: https://github.com/krisk/fuse/blob/main/docs/articles/vs-semantic-search.md

## Getting started

If Fuse.js is the right fit, you can be up and running in under a minute:

```sh
npm install fuse.js
```

```js
import Fuse from 'fuse.js'

const fuse = new Fuse(yourData, {
  keys: ['name', 'description'],
  threshold: 0.4
})

const results = fuse.search('query')
```

See [Getting Started](../getting-started.md) for installation options (CDN, ES modules, CommonJS) and [Fuzzy Search](../fuzzy-search.md) to understand how scoring and thresholds work.

For large datasets that benefit from parallel search, see [Web Workers](../web-workers.md).

--------------------------------

### Complete FuzzySearch component with debounce and highlighting

Source: https://github.com/krisk/fuse/blob/main/docs/articles/using-fuse-with-react.md

A full React component that uses Fuse.js for fuzzy search with debounced input, result highlighting, and a result limit. It recreates the Fuse instance only when items or keys change and caps results to 50 for performance.

```jsx
import { useEffect, useMemo, useState } from 'react'
import Fuse from 'fuse.js'

function useDebounce(value, delay) {
  const [debounced, setDebounced] = useState(value)
  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delay)
    return () => clearTimeout(timer)
  }, [value, delay])
  return debounced
}

function highlightMatches(text, regions = []) {
  if (!regions.length) return text
  const chunks = []
  let lastIndex = 0
  for (const [start, end] of regions) {
    if (start > lastIndex) chunks.push(text.slice(lastIndex, start))
    chunks.push(<mark key={start}>{text.slice(start, end + 1)}</mark>)
    lastIndex = end + 1
  }
  if (lastIndex < text.length) chunks.push(text.slice(lastIndex))
  return chunks
}

function FuzzySearch({ items, keys, itemKey, placeholder = 'Search...' }) {
  const [query, setQuery] = useState('')
  const debouncedQuery = useDebounce(query, 200)

  // Recreate Fuse only when items or keys change
  const fuse = useMemo(
    () => new Fuse(items, { keys, includeMatches: true, threshold: 0.4 }),
    [items, keys]
  )

  // Cap results to keep rendering fast
  const results = debouncedQuery
    ? fuse.search(debouncedQuery, { limit: 50 })
    : []

  return (
    <div>
      <input
        type="text"
        placeholder={placeholder}
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      <ul>
        {results.length > 0
          ? results.map(({ item, matches }) => (
              <li key={item[itemKey]}>
                {keys.map((key) => {
                  const match = matches?.find((m) => m.key === key)
                  return (
                    <span key={key}>
                      {highlightMatches(item[key], match?.indices)}{' '}
                    </span>
                  )
                })}
              </li>
            ))
          : items.slice(0, 50).map((item) => (
              <li key={item[itemKey]}>
                {keys.map((key) => (
                  <span key={key}>{item[key]} </span>
                ))}
              </li>
            ))}
      </ul>
    </div>
  )
}

```

```jsx
<FuzzySearch
  items={products}
  keys={['name', 'description']}
  itemKey="id"
  placeholder="Search products..."
/>

```

--------------------------------

### Basic Fuse.js search component in React

Source: https://github.com/krisk/fuse/blob/main/docs/articles/using-fuse-with-react.md

A search-as-you-type React component that filters a list using Fuse.js. Uses useMemo to create the Fuse instance once, falls back to the full list when the query is empty, and sets threshold to 0.4 for stricter matching.

```jsx
import { useMemo, useState } from 'react'
import Fuse from 'fuse.js'

const books = [
  { title: 'The Great Gatsby', author: 'F. Scott Fitzgerald' },
  { title: 'To Kill a Mockingbird', author: 'Harper Lee' },
  { title: 'One Hundred Years of Solitude', author: 'Gabriel Garcia Marquez' },
  { title: 'The Catcher in the Rye', author: 'J.D. Salinger' },
  { title: 'Brave New World', author: 'Aldous Huxley' },
]

function BookSearch() {
  const [query, setQuery] = useState('')

  // Create the Fuse instance once — the index is built at construction time
  const fuse = useMemo(() => {
    return new Fuse(books, {
      keys: ['title', 'author'], // fields to search
      threshold: 0.4,            // 0 = exact, 1 = match anything
    })
  }, [])

  const results = query ? fuse.search(query) : []

  // Show search results when there's a query, full list otherwise
  const displayItems = results.length > 0
    ? results.map(({ item }) => item)
    : books

  return (
    <div>
      <input
        type="text"
        placeholder="Search books..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      <ul>
        {displayItems.map((book) => (
          <li key={book.title}>
            {book.title} — {book.author}
          </li>
        ))}
      </ul>
    </div>
  )
}
```
