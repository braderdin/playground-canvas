# @supabase/supabase-js — ssr cookies auth channel broadcast presence

- Category: Supabase_BaaS_RLS
- Library ID: /supabase/supabase-js
- Source: Context7 MCP

### Per-session SSR client for Node (createServerClient with cookie storage)

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/supabase-js/test/integration/next/lib/supabase/server.ts

Creates a fresh Supabase SSR client per request on the Node server using @supabase/ssr's createServerClient, wiring the request cookie store via getAll/setAll so each server session carries its own auth session (and therefore can call supabase.auth.signInWithPassword, signUp, verifyOtp, resetPasswordForEmail, updateUser, getUser, refreshSession, signOut, and mfa.* on that per-session client).

```typescript
import { createServerClient } from '@supabase/ssr'
import { cookies } from 'next/headers'

export async function createClient() {
  const cookieStore = await cookies()

  return createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!,
    {
      cookies: {
        getAll() {
          return cookieStore.getAll()
        },
        setAll(cookiesToSet) {
          try {
            cookiesToSet.forEach(({ name, value, options }) =>
              cookieStore.set(name, value, options)
            )
          } catch {
            // The `setAll` method was called from a Server Component.
            // This can be ignored if you have middleware refreshing
            // user sessions.
          }
        },
      },
    }
  )
}
```

--------------------------------

### Presence

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/realtime-js/README.md

## Presence

Your client can track and sync state that's stored in the channel.

```js
// Setup...

const channel = client.channel('presence-test', {
  config: {
    presence: {
      key: '',
    },
  },
})

channel.on('presence', { event: 'sync' }, () => {
  console.log('Online users: ', channel.presenceState())
})

channel.on('presence', { event: 'join' }, ({ newPresences }) => {
  console.log('New users have joined: ', newPresences)
})

channel.on('presence', { event: 'leave' }, ({ leftPresences }) => {
  console.log('Users have left: ', leftPresences)
})

channel.subscribe(async (status) => {
  if (status === 'SUBSCRIBED') {
    const status = await channel.track({ user_id: 1 })
    console.log(status)
  }
})
```

> `config.presence.enabled` (set automatically if you add an `.on('presence', ...)` listener)
> controls whether _this_ client receives presence state and updates from other clients —
> without it, `presenceState()` stays empty for you. It does not affect whether other clients
> see you: calling `track()` always makes you visible to subscribers that do have presence
> enabled. On RLS-protected channels, receiving presence updates additionally requires the
> `presence.read` policy to authorize this client.

--------------------------------

### Track and sync presence state with channel.track()

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/realtime-js/README.md

Sets up a channel with presence config and listens for sync, join, and leave events. After subscribing, call channel.track() to make the client visible to other subscribers. Note that presence updates are only received if config.presence.enabled is true (set automatically when adding a presence listener) and, on RLS-protected channels, the presence.read policy is required.

```javascript
// Setup...

const channel = client.channel('presence-test', {
  config: {
    presence: {
      key: '',
    },
  },
})

channel.on('presence', { event: 'sync' }, () => {
  console.log('Online users: ', channel.presenceState())
})

channel.on('presence', { event: 'join' }, ({ newPresences }) => {
  console.log('New users have joined: ', newPresences)
})

channel.on('presence', { event: 'leave' }, ({ leftPresences }) => {
  console.log('Users have left: ', leftPresences)
})

channel.subscribe(async (status) => {
  if (status === 'SUBSCRIBED') {
    const status = await channel.track({ user_id: 1 })
    console.log(status)
  }
})
```

--------------------------------

### channel.send({ type: 'broadcast', event, payload })

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/realtime-js/README.md

Sends a broadcast message to other clients listening to the same channel. The promise resolves when the message is sent, or when the server acknowledges if ack is true.

```APIDOC
## channel.send({ type: 'broadcast', event, payload })

### Description
Sends a broadcast message to other clients listening to the same channel. The promise resolves when the message is sent, or when the server acknowledges if ack is true.

### Method
send

### Parameters
#### Request Body
- **type** (string) - Required - Must be 'broadcast'.
- **event** (string) - Required - The event name.
- **payload** (object) - Required - The data to send.

### Response
#### Success Response
- **ack** (boolean) - If true, the promise resolves after server acknowledgment.

### Request Example
```js
await channel.send({
  type: 'broadcast',
  event: 'some-event',
  payload: { hello: 'world' },
})
```
```

--------------------------------

### Send and receive broadcast messages on a channel

Source: https://github.com/supabase/supabase-js/blob/master/packages/core/realtime-js/README.md

Sets up a channel with broadcast options ack and self set to false, listens for an event, and sends a broadcast message after subscribing. Set ack to true to resolve the send promise on server acknowledgment; set self to true to receive your own broadcast.

```javascript
// Setup...

const channel = client.channel('broadcast-test', { broadcast: { ack: false, self: false } })

channel.on('broadcast', { event: 'some-event' }, (payload) => console.log(payload))

channel.subscribe(async (status) => {
  if (status === 'SUBSCRIBED') {
    // Send message to other clients listening to 'broadcast-test' channel
    await channel.send({
      type: 'broadcast',
      event: 'some-event',
      payload: { hello: 'world' },
    })
  }
})
```
