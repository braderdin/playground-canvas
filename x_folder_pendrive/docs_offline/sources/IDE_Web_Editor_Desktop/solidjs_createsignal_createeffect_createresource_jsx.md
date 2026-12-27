# solidjs — createSignal createEffect createResource JSX

- Category: IDE_Web_Editor_Desktop
- Library ID: /websites/solidjs
- Source: Context7 MCP

### createSignal

Source: https://docs.solidjs.com/reference/solid-js/reactivity/create-signal/

Creates a reactive signal with a getter and setter. The getter reads the current value and tracks it in the surrounding scope; the setter updates the value either with a new value or an updater function.

```APIDOC
## createSignal

### Description
Creates a reactive signal with a getter and setter. The getter reads the current value and tracks it in the surrounding scope; the setter updates the value either with a new value or an updater function.

### Parameters
- **value** (`Exclude<T, Function>`) - Required - Initial value. Pass a function through the `fn` form instead; a function here is rejected by the types.
- **options** (`SignalOptions<T>`) - Optional - Debug `name` and `equals` comparator. The function form also accepts `MemoOptions<T>`, including `loadingValue`.
- **fn** (`ComputeFunction<T | undefined, T>`) - Optional - Compute function for the writable-memo form: `(prev) => next`, where `next` may also be a promise or an `AsyncIterable`. The signal starts as `fn()`, recomputes when tracked sources change, and the setter overrides the value locally until the next recompute.

### Return Value
`[state: Accessor<T>, setState: Setter<T>]` - A tuple. The accessor reads the value and tracks it in the surrounding scope; the setter takes a new value or an updater `(prev) => next`.

### Request Example
```ts
const [count, setCount] = createSignal(0);

count(); // 0
setCount(1); // explicit value
setCount((c) => c + 1); // updater
```

```ts
// Writable memo: derives from `fn()` and can be written like a signal.
const [user, setUser] = createSignal(() => fetchUser(userId()));

// A write lands at once and never re-runs `fn` on its own; when `userId`
// changes, in the same update or later, `fn` re-runs and receives the
// written value as `prev`. While a transaction holds a re-derived value, a
// write from outside it does not replace that derivation — it becomes its
// `prev`.
setUser({ ...user(), name: "Alice" });
```
```

--------------------------------

### createEffect

Source: https://docs.solidjs.com/reference/solid-js/reactivity/create-effect/

Creates a reactive effect with separate compute and effect phases. The compute function runs reactively and returns a value passed to the effect function, which runs imperatively after the queue flushes. Supports an optional EffectBundle for error handling.

```APIDOC
## createEffect

### Description
Creates a reactive effect with separate compute and effect phases. The compute function runs reactively and returns a value passed to the effect function, which runs imperatively after the queue flushes. Supports an optional EffectBundle for error handling.

### Signature
```ts
function createEffect<const T>(
	compute: ComputeFunction<undefined | NoInfer<T>, T>,
	effectFn: EffectFunction<NoInfer<T>, T> | EffectBundle<NoInfer<T>, T>,
	options?: EffectOptions
): void;
```

### Parameters
- **compute** (`ComputeFunction<undefined | NoInfer<T>, T>`) - Required - A function that receives its previous value and returns a new value used to react on a computation.
- **effectFn** (`EffectFunction<NoInfer<T>, T> | EffectBundle<NoInfer<T>, T>`) - Required - A function that receives the new value and is used to perform side effects (return a cleanup function), or an `EffectBundle` with `effect` and `error` handlers.
- **options** (`EffectOptions`) - Optional - `name`, `defer`, `schedule`, `transparent`, `deferStream`, and `ssrSource`.

### Import
```ts
import { createEffect } from "solid-js";
```

### Usage Notes
- `compute(prev)` runs reactively — put all reactive reads here. The returned value is passed to `effect` and is also the new "previous" value for the next run.
- `effect(next, prev?)` runs imperatively (untracked) after the queue flushes. Put DOM writes / fetch / logging / subscriptions here. It may return a cleanup function which runs before the next effect or on disposal.
- Reactive reads inside `effect` will *not* re-trigger this effect — that's intentional. If you need a single-phase tracked effect, use `createTrackedEffect` (with the tradeoffs noted there).
- Pass an `EffectBundle` (`{ effect, error }`) instead of a plain function to intercept errors thrown from the compute or effect phases.
```

--------------------------------

### createEffect with compute and effect functions

Source: https://docs.solidjs.com/concepts/reactivity/

createEffect takes a compute function (tracked) and an effect function (untracked) that receives the computed value and previous value. Use for side effects like localStorage writes.

```tsx
import { createEffect, createSignal } from "solid-js";

const [quantity, setQuantity] = createSignal(1);

createEffect(
	() => quantity(),
	(value, previous) => {
		localStorage.setItem("cart:quantity", String(value));
		console.log({ previous, value });
	}
);
```

--------------------------------

### Solid 1: createResource with .loading and Show

Source: https://docs.solidjs.com/migration/data-fetching-from-solid-1/

Original Solid 1 pattern using createResource with a loading flag and Show to display a spinner on first load and refetch.

```tsx
// Solid 1
const [orders] = createResource(() => filters(), fetchOrders);

<Show when={!orders.loading} fallback={<Spinner />}>
	<OrderTable orders={orders()!} />
</Show>;
```

--------------------------------

### Effects

Source: https://docs.solidjs.com/concepts/reactivity/

## Effects

Signals, functions, and memos move data toward the JSX.
An effect moves data out of Solid, into something Solid does not own: the browser's storage, the document title, a chart library, a WebSocket.

[`createEffect`](/reference/solid-js/reactivity/create-effect) takes two functions.
The first is the compute function; it runs in a tracking scope and returns a value.
The second is the effect function; it receives that value and does the imperative work.
It runs untracked, after the update has landed and the DOM reflects it:

```tsx
import { createEffect, createSignal } from "solid-js";

const [quantity, setQuantity] = createSignal(1);

createEffect(
	() => quantity(),
	(value, previous) => {
		localStorage.setItem("cart:quantity", String(value));
		console.log({ previous, value });
	}
);
```

Put every read that should re-run the effect in the compute function.
A signal read in the effect function is not tracked, so changing it does not re-run the effect.
Splitting the two phases keeps the dependency list visible: the compute function is the list.

The effect function can return a cleanup.
Solid runs the cleanup before the next effect run and when the owning component is disposed:

```tsx
createEffect(
	() => productId(),
	(id) => {
		const source = new EventSource(`/stock/${id}`);
		source.onmessage = (event) => setStock(Number(event.data));
		return () => source.close();
	}
);
```

A cleanup function and `undefined` are the only return values the effect function accepts.
A setter returns the value it set, so write `(value) => { setDraft(value); }` with braces, not `(value) => setDraft(value)`; the development build throws on any other return value.

Before you write an effect, check whether the value could be a derived function or memo instead.
An effect that copies one signal into another creates a second copy of the same state, and the two copies are briefly out of step on every update.
The guide [Avoid unnecessary effects](/guides/avoid-unnecessary-effects) works through the common cases: derived values, async data, editable copies of props, and event-driven work.
