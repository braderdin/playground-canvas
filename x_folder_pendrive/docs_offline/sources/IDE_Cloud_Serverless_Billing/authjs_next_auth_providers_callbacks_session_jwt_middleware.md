# authjs — next-auth providers callbacks session jwt middleware

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/authjs_dev
- Source: Context7 MCP

### NextAuthConfig > callbacks > jwt

Source: https://authjs.dev/reference/nextjs

###### jwt()?

```
optional jwt: (params) => Awaitable<null | JWT>;
```

This callback is called whenever a JSON Web Token is created (i.e. at sign in) or updated (i.e whenever a session is accessed in the client). Anything you return here will be saved in the JWT and forwarded to the session callback. There you can control what should be returned to the client. Anything else will be kept from your frontend. The JWT is encrypted by default via your AUTH\_SECRET environment variable.

`session` callback

###### Parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `params` | { `account`: `null` | `Account`; `isNewUser`: `boolean`; `profile`: `Profile`; `session`: `any`; `token`: `JWT`; `trigger`: `"signIn"` | `"update"` | `"signUp"`; `user`: | `AdapterUser` | `User`; } | \- |
| `params.account`? | `null` | `Account` | Contains information about the provider that was used to sign in. Also includes TokenSet **Note** available when `trigger` is `"signIn"` or `"signUp"` |
| `params.isNewUser`? | `boolean` | **Deprecated** use `trigger === "signUp"` instead |
| `params.profile`? | `Profile` | The OAuth profile returned from your provider. (In case of OIDC it will be the decoded ID Token or /userinfo response) **Note** available when `trigger` is `"signIn"`. |
| `params.session`? | `any` | When using AuthConfig.session `strategy: "jwt"`, this is the data sent from the client via the `useSession().update` method. ⚠ Note, you should validate this data before using it. |
| `params.token` | `JWT` | When `trigger` is `"signIn"` or `"signUp"`, it will be a subset of JWT, `name`, `email` and `image` will be included. Otherwise, it will be the full JWT for subsequent calls. |
| `params.trigger`? | `"signIn"` | `"update"` | `"signUp"` | Check why was the jwt callback invoked. Possible reasons are: - user sign-in: First time the callback is invoked, `user`, `profile` and `account` will be present. - user sign-up: a user is created for the first time in the database (when AuthConfig.session.strategy is set to `"database"`) - update event: Triggered by the `useSession().update` method. In case of the latter, `trigger` will be `undefined`. |
| `params.user` | | `AdapterUser` | `User` | Either the result of the OAuthConfig.profile or the CredentialsConfig.authorize callback. **Note** available when `trigger` is `"signIn"` or `"signUp"`. Resources: - Credentials Provider - User database model |

###### Returns

`Awaitable`<`null` | `JWT`>

--------------------------------

### Persist role with JWT - Next.js

Source: https://authjs.dev/guides/role-based-access-control

Configure NextAuth with Google provider and JWT session strategy. The profile callback returns the role, the jwt callback persists it to the token, and the session callback exposes it on the client.

```TypeScript
import NextAuth from "next-auth"
import Google from "next-auth/providers/google"
 
export const { handlers, auth } = NextAuth({
  providers: [
    Google({
      profile(profile) {
        return { role: profile.role ?? "user", ...profile }
      },
    }),
  ],
  callbacks: {
    jwt({ token, user }) {
      if (user) token.role = user.role
      return token
    },
    session({ session, token }) {
      session.user.role = token.role
      return session
    },
  },
})
```

--------------------------------

### Export auth as middleware

Source: https://authjs.dev/reference/nextjs

In middleware.ts, export the auth method as middleware to keep the user session alive. Authentication is done by the callbacks.authorized callback.

```typescript
export { auth as middleware } from "./auth"
```

--------------------------------

### session()

Source: https://authjs.dev/reference/core

This callback is called whenever a session is checked (i.e. when invoking the `/api/session` endpoint, using `useSession` or `getSession`). The return value will be exposed to the client, so be careful what you return here; if you want to make anything available to the client which you've added to the token through the JWT callback, you have to explicitly return it here as well.

```APIDOC
## session()

### Description
This callback is called whenever a session is checked (i.e. when invoking the `/api/session` endpoint, using `useSession` or `getSession`). The return value will be exposed to the client, so be careful what you return here; if you want to make anything available to the client which you've added to the token through the JWT callback, you have to explicitly return it here as well.

### Parameters
- `params` (object) - Required - Contains the callback parameters.
  - `params.session` (object) - Required - The session object.
    - `params.session.user` (AdapterUser) - Required - The user object.
  - `params.user` (AdapterUser) - Required - The user object (only available when using database session strategy).
  - `params.token` (JWT) - Required - The JWT token (only available when using jwt session strategy).
  - `params.newSession` (any) - Optional - New session data.
  - `params.trigger` (string) - Optional - Trigger type, e.g., "update".

### Returns
`Awaitable<Session | DefaultSession>`

### Example
```js
callbacks: {
  async session({ session, token, user }) {
    // Send properties to the client, like an access_token from a provider.
    session.accessToken = token.accessToken
 
    return session
  }
}
```
```

--------------------------------

### session()?

Source: https://authjs.dev/reference/nextjs

###### session()?

This callback is called whenever a session is checked. (i.e. when invoking the `/api/session` endpoint, using `useSession` or `getSession`). The return value will be exposed to the client, so be careful what you return here! If you want to make anything available to the client which you’ve added to the token through the JWT callback, you have to explicitly return it here as well.

⚠ By default, only a subset (email, name, image) of the token is returned for increased security.

The token argument is only available when using the jwt session strategy, and the user argument is only available when using the database session strategy.
