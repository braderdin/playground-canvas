# react — useState useEffect useRef useMemo useContext custom hooks

- Category: Web_Frontend_TS_MDN
- Library ID: /reactjs/react.dev
- Source: Context7 MCP

### Memoizing Hook return values with useMemo

Source: https://github.com/reactjs/react.dev/blob/main/src/content/reference/rules/components-and-hooks-must-be-pure.md

Custom Hooks can use incoming arguments as dependencies in `useMemo` to cache computed values.

```javascript
function useIconStyle(icon) {
  const theme = useContext(ThemeContext);

  return useMemo(() => {
    const newIcon = { ...icon };
    if (icon.enabled) {
      newIcon.className = computeStyle(icon, theme);
    }
    return newIcon;
  }, [icon, theme]);
}
```

--------------------------------

### Type useContext with createContext and custom Hook

Source: https://github.com/reactjs/react.dev/blob/main/src/content/learn/typescript.md

Shows how the context value type is inferred from the value passed to createContext. Use a custom Hook to consume the context in a child component.

```tsx
import { createContext, useContext, useState } from 'react';

type Theme = "light" | "dark" | "system";
const ThemeContext = createContext<Theme>("system");

const useGetTheme = () => useContext(ThemeContext);

export default function MyApp() {
  const [theme, setTheme] = useState<Theme>('light');

  return (
    <ThemeContext value={theme}>
      <MyComponent />
    </ThemeContext>
  )
}

function MyComponent() {
  const theme = useGetTheme();

  return (
    <div>
      <p>Current theme: {theme}</p>
    </div>
  )
}
```

--------------------------------

### Solution: Extract useCounter Hook into useCounter.js

Source: https://github.com/reactjs/react.dev/blob/main/src/content/learn/reusing-logic-with-custom-hooks.md

Custom Hook implementation that encapsulates the useState and useEffect logic and returns the current count value to the Counter component.

```javascript
import { useCounter } from './useCounter.js';

export default function Counter() {
  const count = useCounter();
  return <h1>Seconds passed: {count}</h1>;
}
```

```javascript
import { useState, useEffect } from 'react';

export function useCounter() {
  const [count, setCount] = useState(0);
  useEffect(() => {
    const id = setInterval(() => {
      setCount(c => c + 1);
    }, 1000);
    return () => clearInterval(id);
  }, []);
  return count;
}
```

--------------------------------

### Defining the useOnlineStatus custom Hook

Source: https://github.com/reactjs/react.dev/blob/main/src/content/learn/reusing-logic-with-custom-hooks.md

Declares `useOnlineStatus` to track network connectivity with `useState` and manage `online` and `offline` browser event listeners via `useEffect`.

```javascript
function useOnlineStatus() {
  const [isOnline, setIsOnline] = useState(true);
  useEffect(() => {
    function handleOnline() {
      setIsOnline(true);
    }
    function handleOffline() {
      setIsOnline(false);
    }
    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);
    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);
  return isOnline;
}
```

--------------------------------

### Typed useMemo value passed to a useContext provider (TypeScript)

Source: https://github.com/reactjs/react.dev/blob/main/src/content/learn/typescript.md

From the TypeScript guide: when a context has no sensible default you create it as ContextShape | null, consume it via a typed Hook that throws if it is missing, and memoize the provider value with useMemo before passing it to the Context provider, so the locale/theme-like value is stable across renders.

```typescript
import { createContext, useContext, useState, useMemo } from 'react';

// This is a simpler example, but you can imagine a more complex object here
type ComplexObject = {
  kind: string
};

// The context is created with `| null` in the type, to accurately reflect the default value.
const Context = createContext<ComplexObject | null>(null);

// The `| null` will be removed via the check in the Hook.
const useGetComplexObject = () => {
  const object = useContext(Context);
  if (!object) { throw new Error("useGetComplexObject must be used within a Provider") }
  return object;
}

export default function MyApp() {
  const object = useMemo(() => ({ kind: "complex" }), []);

  return (
    <Context value={object}>
      <MyComponent />
    </Context>
  )
}

function MyComponent() {
  const object = useGetComplexObject();

  return (
    <div>
      <p>Current object: {object.kind}</p>
    </div>
  )
}
```
