# react-hook-form — useForm register handleSubmit watch errors zod

- Category: Web_Browser_SQL_State_JS
- Library ID: /react-hook-form/react-hook-form
- Source: Context7 MCP

### useForm with zodResolver, defaultValues, and async submit

Source: https://github.com/react-hook-form/react-hook-form

Shows typed form values, schema validation with zod, default values, and mode 'onTouched'. The submit handler posts to an API and catches errors; handleSubmit re-throws errors from onValid so callers can catch them.

```tsx
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

type FormValues = { email: string; age: number };
const schema = z.object({
  email: z.string().email(),
  age: z.number().min(18),
});

function App() {
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<FormValues>({
    resolver: zodResolver(schema),
    defaultValues: { email: '', age: 18 },
    mode: 'onTouched',
  });

  const onSubmit = async (data: FormValues) => {
    try {
      await fetch('/api/user', { method: 'POST', body: JSON.stringify(data) });
    } catch (error) {
      // handleSubmit re-throws errors thrown inside onValid,
      // so callers may catch them
      console.error(error);
    }
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register('email')} />
      {errors.email && <p>{errors.email.message}</p>}
      <button disabled={isSubmitting} type="submit">Submit</button>
    </form>
  );
}
```

--------------------------------

### UseFormWatch

Source: https://github.com/react-hook-form/react-hook-form

Watches form values and triggers re-renders or subscriptions depending on the overload used. Provides multiple call signatures for different use cases.

```APIDOC
## UseFormWatch

### Description
Watch and subscribe to form updates and changes. The overloads allow watching all values, specific fields, or subscribing via callback without re-rendering.

### Signatures
```ts
export type UseFormWatch<TFieldValues extends FieldValues> = {
  (): TFieldValues;
  <TFieldNames extends readonly FieldPath<TFieldValues>[]>(
    names: readonly [...TFieldNames],
    defaultValue?: DeepPartial<TFieldValues>,
  ): FieldPathValues<TFieldValues, TFieldNames>;
  <TFieldName extends FieldPath<TFieldValues>>(
    name: TFieldName,
    defaultValue?: FieldPathValue<TFieldValues, TFieldName>,
  ): FieldPathValue<TFieldValues, TFieldName>;
  (
    callback: WatchObserver<TFieldValues>,
    defaultValues?: DeepPartial<TFieldValues>,
  ): Subscription;
};
```

### Overloads
- **()** - Returns the entire form values.
- **(names, defaultValue?)** - Returns an array of field values for the given names.
- **(name, defaultValue?)** - Returns the single field value for the given name.
- **(callback, defaultValues?)** - Subscribes to field changes and returns an unsubscribe function.

### Returns
- For value forms: the field values.
- For callback form: a Subscription object with an `unsubscribe` function.
```

--------------------------------

### Schema resolvers

Source: https://github.com/react-hook-form/react-hook-form

## Schema resolvers

Set `resolver` and optionally `context` on `useForm`:

```jsx
useForm({
  resolver: zodResolver(z.object({ name: z.string().min(1), age: z.number() })),
  mode: 'onChange',
})
```

A resolver implements the `Resolver` type (`src/types/resolvers.ts`); it
receives the current values, the optional context, and `ResolverOptions`
(`criteriaMode`, `fields`, `names`, `shouldUseNativeValidation`) and must
return a `ResolverResult` — either `{ values, errors: {} }` or
`{ values: {}, errors }`. When a resolver is set, all per-field built-in rules
are ignored; `_runSchema` in `src/logic/createFormControl.ts` runs the resolver
and `schemaErrorLookup` maps schema errors back to registered field names.
The returned `values` from a successful resolver result become the data passed
to `handleSubmit`'s `onValid` (this is how
`TTransformedValues` is produced).

--------------------------------

### useForm

Source: https://github.com/react-hook-form/react-hook-form

Core hook for managing a form. Returns all methods and state for registration, validation, and submission.

```APIDOC
## useForm

### Description
Core hook for managing a form. Returns all methods and state for registration, validation, and submission.

### Signature
```ts
export function useForm<
  TFieldValues extends FieldValues = FieldValues,
  TContext = any,
  TTransformedValues = TFieldValues,
>(
  props: UseFormProps<TFieldValues, TContext, TTransformedValues> = {},
): UseFormReturn<TFieldValues, TContext, TTransformedValues>
```

### Parameters
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| props | `UseFormProps<TFieldValues, TContext, TTransformedValues>` | no | `{}` | Configuration object; every member optional. See `UseFormProps` in [types.md](../types.md#useformprops) and [configuration.md](../configuration.md). Key members: `mode` (`onSubmit` by default), `reValidateMode` (`onChange`), `defaultValues`, `values`, `errors`, `resolver`, `context`, `shouldFocusError` (`true`), `shouldUnregister`, `shouldUseNativeValidation`, `progressive`, `criteriaMode`, `delayError`, `disabled`, `formControl`, `validate`, `resetOptions`. |

### Returns
`UseFormReturn<TFieldValues, TContext, TTransformedValues>` — the form control API. The returned object contains exactly (see `UseFormReturn` in [types.md](../types.md#useformreturn)): `watch`, `getValues`, `getErrors`, `getFieldState`, `setError`, `clearErrors`, `setValue`, `setValues`, `trigger`, `formState`, `resetField`, `reset`, `resetDefaultValues`, `handleSubmit`, `unregister`, `control`, `register`, `setFocus`, `subscribe`.

The hook keeps a single instance of this object across renders (in a ref, created via `createFormControl` from `src/logic/createFormControl.ts`), integrates it with React state (`formState` useState + subscription) and re-computes `formState.defaultValues` on every render. When `props.formControl` is provided, that passed control object is reused (`_formControl.current = { ...props.formControl, formState }`) and `defaultValues` are applied with `reset`. Internal defaults come from `defaultOptions` and `DEFAULT_FORM_STATE` in `src/logic/createFormControl.ts`:

```ts
export const defaultOptions = {
  mode: VALIDATION_MODE.onSubmit,
  reValidateMode: VALIDATION_MODE.onChange,
  shouldFocusError: true,
} as const;

export const DEFAULT_FORM_STATE = {
  submitCount: 0,
  isDirty: false,
  isReady: false,
  isValidating: false,
  isSubmitted: false,
  isSubmitting: false,
  isSubmitSuccessful: false,
  isValid: false,
  touchedFields: {},
  dirtyFields: {},
  validatingFields: {},
};
```

### Behaviour details
- `props.values` are applied through `control._reset(values, { keepFieldsRef: true, ...resetOptions })` whenever they change (deep comparison against the previous `values`).
- `props.errors` are pushed via `control._setErrors` on change; removing the prop clears them.
- `mode` / `reValidateMode` prop changes update `control._options` live.
- `disabled` prop toggles the whole form via `control._disableForm`, which sets `ref.disabled` on every registered input (and `refs` of radio/checkbox groups) and publishes `{ disabled }`.
- When `shouldUnregister` is on, unmounted fields are unregistered and values removed (see `useForm` effect calling `control._removeUnmounted()` after every render).
- `useResyncOnReconnect` (see `src/useResyncOnReconnect.ts`) is used to snapshot and resync form state across React Fast-Refresh-style reconnects.
- The returned `formState` is a proxy (`getProxyFormState`, see `src/logic/getProxyFormState.ts`) wrapping the React `useState` value so reads track which parts of state are subscribed.

### Runtime default option merging
`useForm` builds `control._options` on every render from the previous props, stripping removed options back to their defaults (`RESET_OPTIONS` in the hook source), e.g. removing `resolver` resets it to `undefined`, removing `disabled` sets it back to `false`.
```

--------------------------------

### useForm with zodResolver: zod 4 input vs output type generics

Source: https://github.com/react-hook-form/react-hook-form/blob/master/src/__typetest__/form.test-d.ts

Type tests proving that when useForm is given a zod schema resolver, handleSubmit data and watch values are inferred from the schema output type (z.ZodSchema<Output, any, Input>), including after a .transform() where the input and output types differ. The mockZodResolver mirrors @hookform/resolvers/zod: by default it returns Resolver<Input, Context, Output> (transformed values), while resolverOptions.raw: true returns the input type. This is how react-hook-form's TTransformedValues generic ties into zod 4's input/output generics.

```typescript
/** it should correctly infer the output type from a schema */ {
  /* eslint-disable react-hooks/rules-of-hooks */
  const form = useForm({
    resolver: mockZodResolver(schema),
  });

  const watchedId = form.watch('id');
  type _t1 = Expect<Equal<typeof watchedId, number>>;

  form.handleSubmit((data) => {
    type _t = Expect<Equal<typeof data, { id: number }>>;
  });
}

/** it should correctly infer the output type from a zod schema with a transform */ {
  /* eslint-disable react-hooks/rules-of-hooks */
  const form = useForm({
    resolver: mockZodResolver(
      z.object({ id: z.number().transform((val) => String(val)) }),
    ),
  });

  form.handleSubmit((data) => {
    type _t = Expect<Equal<typeof data, { id: string }>>;
  });
}

// ...

export function mockZodResolver<Input extends FieldValues, Context, Output>(
  schema: z.ZodSchema<Output, any, Input>,
  schemaOptions?: Partial<z.ParseParams>,
  resolverOptions?: {
    mode?: 'async' | 'sync';
    raw?: false;
  },
): Resolver<Input, Context, Output>;
// passing `resolverOptions.raw: true` you get back the input type
export function mockZodResolver<Input extends FieldValues, Context, Output>(
  schema: z.ZodSchema<Output, any, Input>,
  schemaOptions: Partial<z.ParseParams> | undefined,
  resolverOptions: {
    mode?: 'async' | 'sync';
    raw: true;
  },
): Resolver<Input, Context, Input>;
```
