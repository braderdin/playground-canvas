# pocketbase — collection auth realtime filter javascript python

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/pocketbase_io
- Source: Context7 MCP

### JavaScript subscribe and unsubscribe example

Source: https://pocketbase.io/docs/api-realtime/

Shows how to subscribe to realtime changes in a collection using the PocketBase JavaScript SDK. Includes optional authentication, subscribing to all records or a specific record, and unsubscribing.

```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('http://127.0.0.1:8090');

...

// (Optionally) authenticate
await pb.collection('users').authWithPassword('test@example.com', '1234567890');

// Subscribe to changes in any record in the collection
pb.collection('example').subscribe('*', function (e) {
    console.log(e.action);
    console.log(e.record);
}, { /* other options like expand, custom headers, etc. */ });


// Subscribe to changes only in the specified record
pb.collection('example').subscribe('RECORD_ID', function (e) {
    console.log(e.action);
    console.log(e.record);
}, { /* other options like expand, custom headers, etc. */ });


// Unsubscribe
pb.collection('example').unsubscribe('RECORD_ID'); // remove all 'RECORD_ID' subscriptions
pb.collection('example').unsubscribe('*'); // remove all '*' topic subscriptions
pb.collection('example').unsubscribe(); // remove all subscriptions in the collection
```

--------------------------------

### Filters syntax

Source: https://pocketbase.io/docs/api-rules-and-filters/

You can find information about the available fields in your collection API rules tab:

There is autocomplete to help guide you while typing the rule filter expression, but in general you have access to **3 groups of fields**:

- **Your Collection schema fields** 
 This includes all nested relation fields too, ex. `someRelField.status != "pending"`
- `**@request.***` 
 Used to access the current request data, such as query parameters, body/form fields, authorized user state, etc.
 - `@request.context` - the context where the rule is used (ex. `@request.context != "oauth2"`) 
 The currently supported context values are `default`, `oauth2`, `otp`, `password`, `realtime`, `protectedFile`.
 - `@request.method` - the HTTP request method (ex. `@request.method = "GET"`)
 - `@request.headers.*` - the request headers as string values (ex. `@request.headers.x_token = "test"`) 
 Note: All header keys are normalized to lowercase and "-" is replaced with "_" (for example "X-Token" is "x_token").
 - `@request.query.*` - the request query parameters as string values (ex. `@request.query.page = "1"`)
 - `@request.auth.*` - the current authenticated model (ex. `@request.auth.id != ""`)
 - `@request.body.*` - the submitted body parameters (ex. `@request.body.title != ""`) 
 Note: Uploaded files are not part of the `@request.body` because they are evaluated separately (_this behavior may change in the future_).
- `**@collection.***`

 This filter could be used to target other collections that are not directly related to the current one (aka. there is no relation field pointing to it) but both shares a common field value, like for example a category id:

 `@collection.news.categoryId ?= categoryId && @collection.news.author ?= @request.auth.id`

 In case you want to join the same collection multiple times but based on different criteria, you can define an alias by appending `:alias` suffix to the collection name.

    ```
    // see https://ganigeorgiev.com/pocketbase/discussions/3805#comment-gvaf1dd7kg27jls
    @request.auth.id != "" &&
    @collection.courseRegistrations.user ?= id &&
    @collection.courseRegistrations:auth.user ?= @request.auth.id &&
    @collection.courseRegistrations.courseGroup ?= @collection.courseRegistrations:auth.courseGroup
    ```

--------------------------------

### API rules and filters > API rules

Source: https://pocketbase.io/docs/api-rules-and-filters/

**API Rules** are your collection access controls and data filters.

Each collection has **5 rules**, corresponding to the specific API action:

- `listRule`
- `viewRule`
- `createRule`
- `updateRule`
- `deleteRule`

Auth collections have an additional `options.manageRule` used to allow one user (it could be even from a different collection) to be able to fully manage the data of another user (ex. changing their email, password, etc.).

Each rule could be set to:

- **"locked"** - aka. `null`, which means that the action could be performed only by an authorized superuser (**this is the default**)
- **Empty string** - anyone will be able to perform the action (superusers, authorized users and guests)
- **Non-empty string** - only users (authorized or not) that satisfy the rule filter expression will be able to perform this action

--------------------------------

### Realtime messaging

Source: https://pocketbase.io/docs/js-realtime/

By default PocketBase sends realtime events only for Record create/update/delete operations (_and for the OAuth2 auth redirect_), but you are free to send custom realtime messages to the connected clients via the `$app.subscriptionsBroker()` instance.

`$app.subscriptionsBroker().clients()` returns all connected `subscriptions.Client` indexed by their unique connection id.

The current auth record associated with a client could be accessed through `client.get("auth")`

Note that a single authenticated user could have more than one active realtime connection (aka. multiple clients). This could happen for example when opening the same app in different tabs, browsers, devices, etc.

Below you can find a minimal code sample that sends a JSON payload to all clients subscribed to the "example" topic:

--------------------------------

### client.Get(apis.RealtimeClientAuthKey)

Source: https://pocketbase.io/docs/go-realtime/

Accesses the current auth record associated with a realtime client. This is useful for identifying the user behind a connection.

```APIDOC
## client.Get(apis.RealtimeClientAuthKey)

### Description
Retrieves the auth record associated with the client. Note that a single authenticated user can have multiple active realtime connections (e.g., multiple tabs).

### Method
Method call (Go SDK)

### Endpoint
`client.Get(apis.RealtimeClientAuthKey)`

### Returns
- **auth.Record** - The auth record of the client, or nil if unauthenticated.

```
