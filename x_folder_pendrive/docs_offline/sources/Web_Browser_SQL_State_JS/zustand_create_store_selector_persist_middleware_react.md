# zustand — create store selector persist middleware react

- Category: Web_Browser_SQL_State_JS
- Library ID: /pmndrs/zustand
- Source: Context7 MCP

### TypeScript usage with devtools and persist middleware

Source: https://github.com/pmndrs/zustand/blob/main/README.md

Basic TypeScript usage requires writing create<State>()(...) instead of create(...). This example shows a store with the devtools and persist middleware, including the required import of '@redux-devtools/extension' for devtools typing. The persist middleware stores the state under the name 'bear-storage'.

```ts
import { create } from 'zustand'
import { devtools, persist } from 'zustand/middleware'
import type {} from '@redux-devtools/extension' // required for devtools typing

interface BearState {
  bears: number
  increase: (by: number) => void
}

const useBearStore = create<BearState>()(
  devtools(
    persist(
      (set) => ({
        bears: 0,
        increase: (by) => set((state) => ({ bears: state.bears + by })),
      }),
      {
        name: 'bear-storage',
      },
    ),
  ),
)
```

--------------------------------

### Persist middleware with custom storage

Source: https://github.com/pmndrs/zustand/blob/main/README.md

Wrap a Zustand store with the `persist` middleware to save its state to storage. The example uses `sessionStorage` via `createJSONStorage` and names the storage key 'food-storage'. By default, `localStorage` is used if no storage is specified.

```jsx
import { create } from 'zustand'
import { persist, createJSONStorage } from 'zustand/middleware'

const useFishStore = create(
  persist(
    (set, get) => ({
      fishes: 0,
      addAFish: () => set({ fishes: get().fishes + 1 }),
    }),
    {
      name: 'food-storage', // name of the item in the storage (must be unique)
      storage: createJSONStorage(() => sessionStorage), // (optional) by default, 'localStorage' is used
    },
  ),
)
```

--------------------------------

### Bind components to the zustand store

Source: https://github.com/pmndrs/zustand/blob/main/README.md

Use the store hook in components without providers. Select state to trigger re-renders on changes.

```jsx
function BearCounter() {
  const bears = useBearStore((state) => state.bears)
  return <h1>{bears} around here ...</h1>
}

function Controls() {
  const increasePopulation = useBearStore((state) => state.increasePopulation)
  return <button onClick={increasePopulation}>one up</button>
}
```

--------------------------------

### Selecting multiple state slices with individual selectors

Source: https://github.com/pmndrs/zustand/blob/main/README.md

Uses strict equality (old === new) by default, efficient for atomic state picks.

```jsx
const nuts = useBearStore((state) => state.nuts)
const honey = useBearStore((state) => state.honey)
```

--------------------------------

### Selecting multiple slices with useShallow for object, array, and mapped picks

Source: https://github.com/pmndrs/zustand/blob/main/README.md

Use useShallow to prevent unnecessary rerenders when selector output does not change by shallow equal. Shows object pick, array pick, and mapped picks.

```jsx
import { create } from 'zustand'
import { useShallow } from 'zustand/react/shallow'

const useBearStore = create((set) => ({
  nuts: 0,
  honey: 0,
  treats: {},
  // ...
}))

// Object pick, re-renders the component when either state.nuts or state.honey change
const { nuts, honey } = useBearStore(
  useShallow((state) => ({ nuts: state.nuts, honey: state.honey })),
)

// Array pick, re-renders the component when either state.nuts or state.honey change
const [nuts, honey] = useBearStore(
  useShallow((state) => [state.nuts, state.honey]),
)

// Mapped picks, re-renders the component when state.treats changes in order, count or keys
const treats = useBearStore(useShallow((state) => Object.keys(state.treats)))
```
