# @supabase/supabase-js — createClient auth from select rpc storage channel

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /supabase/supabase-js
- Source: Context7 MCP

### createClient — client factory

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/supabase-js/src/index.ts

Creates the Supabase Client from a URL, publishable key, and optional SupabaseClientOptions (the third argument, where auth.persistSession and auth.autoRefreshToken are configured). The docstring also demonstrates the { data, error } destructuring used by queries and RPC calls.

```typescript
/**
 * Creates a new Supabase Client.
 *
 * @example Creating a Supabase client
 * ```ts
 * import { createClient } from '@supabase/supabase-js'
 *
 * const supabase = createClient('https://xyzcompany.supabase.co', 'your-publishable-key')
 * const { data, error } = await supabase.from('profiles').select('*')
 * ```
 */
export const createClient = <
  Database = any,
  SchemaNameOrClientOptions extends
    | (string & keyof Omit<Database, '__InternalSupabase'>)
    | { PostgrestVersion: string } = 'public' extends keyof Omit<Database, '__InternalSupabase'>
    ? 'public'
    : string & keyof Omit<Database, '__InternalSupabase'>,
  SchemaName extends string & keyof Omit<Database, '__InternalSupabase'> =
    SchemaNameOrClientOptions extends string & keyof Omit<Database, '__InternalSupabase'>
      ? SchemaNameOrClientOptions
      : 'public' extends keyof Omit<Database, '__InternalSupabase'>
        ? 'public'
        : string & keyof Omit<Omit<Database, '__InternalSupabase'>, '__InternalSupabase'>,
>(
  supabaseUrl: string,
  supabaseKey: string,
  options?: SupabaseClientOptions<SchemaName>
): SupabaseClient<Database, SchemaNameOrClientOptions, SchemaName> => {
  return new SupabaseClient<Database, SchemaNameOrClientOptions, SchemaName>(
    supabaseUrl,
    supabaseKey,
    options
  )
}
```

--------------------------------

### createClient options wiring: db.schema, auth.storageKey/persistSession/storage, global.headers, accessToken

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/supabase-js/src/SupabaseClient.ts

The SupabaseClient constructor resolves createClient's options: `db.schema` is passed to the PostgREST client (`schema: settings.db.schema`), auth settings such as `persistSession`, custom `storage`, and `storageKey` are forwarded via `settings.auth` to the auth client, `global.headers` become the shared request headers, the `accessToken` option replaces the auth client, and a custom storage client is constructed from `options?.storage`.

```typescript
    // default storage key uses the supabase project ref as a namespace
    const defaultStorageKey = `sb-${baseUrl.hostname.split('.')[0]}-auth-token`
    const DEFAULTS = {
      db: DEFAULT_DB_OPTIONS,
      realtime: DEFAULT_REALTIME_OPTIONS,
      auth: { ...DEFAULT_AUTH_OPTIONS, storageKey: defaultStorageKey },
      global: DEFAULT_GLOBAL_OPTIONS,
      tracePropagation: DEFAULT_TRACE_PROPAGATION_OPTIONS,
    }

    const settings = applySettingDefaults(options ?? {}, DEFAULTS)
    this.settings = settings

    this.storageKey = settings.auth.storageKey ?? ''
    this.headers = settings.global.headers ?? {}

    if (!settings.accessToken) {
      this.auth = this._initSupabaseAuthClient(
        settings.auth ?? {},
        this.headers,
        resolveFetch(settings.global.fetch)
      )
    } else {
      this.accessToken = settings.accessToken
// ...
    // The PostgREST client applies the auth wrapper itself, so a per-request fetch
    // passed to `from()` carries the same headers as the client-level fetch.
    this.rest = new PostgrestClient(new URL('rest/v1', baseUrl).href, {
      headers: this.headers,
      schema: settings.db.schema,
      fetch: resolveFetch(settings.global.fetch),
      wrapFetch: (fetch) =>
        fetchWithAuth(
          supabaseKey,
          supabaseUrl,
          this._getSessionToken.bind(this),
          fetch,
          settings.tracePropagation
        ),
      timeout: settings.db.timeout,
      urlLengthLimit: settings.db.urlLengthLimit,
      retry: settings.db.retry,
    })

    this.storage = new SupabaseStorageClient(
      this.storageUrl.href,
      this.headers,
      this.fetch,
      options?.storage
    )
```

--------------------------------

### Browser auth options for a client with no user session

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/supabase-js/src/lib/types.ts

The `auth` options accepted by `createClient`. For a browser client that never attaches a user session, set `persistSession: false` (do not save a logged-in session to storage), `autoRefreshToken: false` (do not auto-refresh tokens), and `detectSessionInUrl: false` (do not detect OAuth grants in the URL). `storageKey` sets the key name used for storing tokens. All default to enabled except `storageKey`.

```typescript
  auth?: {
    /**
     * Automatically refreshes the token for logged-in users. Defaults to true.
     */
    autoRefreshToken?: boolean
    /**
     * Optional key name used for storing tokens in local storage.
     */
    storageKey?: string
    /**
     * Whether to persist a logged-in session to storage. Defaults to true.
     */
    persistSession?: boolean
    /**
     * Detect a session from the URL. Used for OAuth login callbacks. Defaults to true.
     *
     * Can be set to a function to provide custom logic for determining if a URL contains
     * a Supabase auth callback. The function receives the current URL and parsed parameters,
     * and should return true if the URL should be processed as a Supabase auth callback.
     *
     * This is useful when your app uses other OAuth providers (e.g., Facebook Login) that
     * also return access_token in the URL fragment, which would otherwise be incorrectly
     * intercepted by Supabase Auth.
     *
     * @example With custom detection logic
     * ```ts
     * detectSessionInUrl: (url, params) => {
     *   // Ignore Facebook OAuth redirects
     *   if (url.pathname === '/facebook/redirect') return false
     *   // Use default detection for other URLs
     *   return Boolean(params.access_token || params.error_description)
     * }
     * ```
     */
    detectSessionInUrl?: boolean | ((url: URL, params: { [parameter: string]: string }) => boolean)
```

--------------------------------

### Import and create a Supabase client

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/supabase-js/README.md

Import createClient and establish a connection to your Supabase database using your project URL and publishable key.

```js
import { createClient } from '@supabase/supabase-js'

// Create a single supabase client for interacting with your database
const supabase = createClient('https://xyzcompany.supabase.co', 'your-publishable-key')
```

--------------------------------

### Access storage via Supabase client

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/storage-js/README.md

Recommended for frontend applications using @supabase/supabase-js. Uses publishable key and provides access to regular, vector, and analytics buckets.

```javascript
import { createClient } from '@supabase/supabase-js'

// Use publishable key for frontend applications
const supabase = createClient('https://<project_ref>.supabase.co', '<your-publishable-key>')

// Access storage
const storage = supabase.storage

// Access different bucket types
const regularBucket = storage.from('my-bucket')
const vectorBucket = storage.vectors.from('embeddings-bucket')
const analyticsBucket = storage.analytics // Analytics API
```
