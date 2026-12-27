# supabase-py — auth rls policy select insert rpc storage realtime

- Category: Supabase_BaaS_RLS
- Library ID: /supabase/supabase-py
- Source: Context7 MCP

### Call a database function with rpc

Source: https://github.com/supabase/supabase-py/blob/main/src/postgrest/README.md

Invokes a PostgREST RPC function named 'foobar' with the given arguments.

```python
await client.rpc("foobar", {"arg1": "value1", "arg2": "value2"}).execute()
```

--------------------------------

### Insert, select, update, delete operations

Source: https://github.com/supabase/supabase-py/blob/main/src/postgrest/README.md

Shows basic CRUD operations on the 'countries' table using the async client. Update and delete without a filter raise ValueError; use all() to affect all rows.

```python
countries = client.from_("countries")
await countries.insert({"name": "Việt Nam", "capital": "Hà Nội"}).execute()
response = await countries.select("id", "name").execute()
await countries.update({"capital": "Hà Nội"}).eq("name", "Việt Nam").execute()
await countries.delete().eq("name", "Việt Nam").execute()
```

--------------------------------

### postgres_changes()

Source: https://github.com/supabase/supabase-py/blob/main/src/realtime/README.md

Subscribes to Postgres changes on a channel. Returns an async iterator of messages. Supports filters and typed tables.

```APIDOC
## postgres_changes()

### Description
Subscribes to Postgres changes on a channel. Returns an async iterator of messages. Supports filters and typed tables.

### Method
postgres_changes(event, schema=None, table=None, filter=None, select=None)

### Parameters
- **event** (RealtimePostgresChangesListenEvent) - Required - The change event to listen for (INSERT, UPDATE, DELETE)
- **schema** (str) - Optional - Database schema
- **table** (str or Table) - Optional - Table name or typed table
- **filter** (str or Filter) - Optional - Filter expression
- **select** (list) - Optional - Columns to select

### Returns
Async iterator of PostgresChangesMessage or TableChangesMessage

### Example
```python
from realtime import (
    PostgresChangesMessage,
    RealtimeChannelOptions,
    RealtimePostgresChangesListenEvent,
)

options = RealtimeChannelOptions().postgres_changes(
    RealtimePostgresChangesListenEvent.UPDATE,
    schema="public",
    table="users",
    filter="username=eq.Realtime",
    select=["id", "username"],
)

async with client.channel("db-changes", options) as channel:
    async for message in channel.messages():
        if isinstance(message, PostgresChangesMessage):
            change = message.payload
            print(change.event, change.record, change.old_record)
```
```

--------------------------------

### Supabase Realtime Client > Connect

Source: https://github.com/supabase/supabase-py/blob/main/src/realtime/README.md

- The URL is `https://<project_ref>.supabase.co/realtime/v1`, or
  `http://localhost:54321/realtime/v1` with the Supabase CLI.
- Plain `http` or `ws` is only accepted for a loopback host. For any other host,
  pass `allow_insecure_http=True`.
- The token callback runs on connect, on every join and on every heartbeat, so
  it can return a refreshed access token. `client.set_auth()` sends a new token
  to the joined channels right away.
- `RealtimeClient(url, get_token)` connects when the first channel subscribes
  and closes the connection when the last channel leaves or on `aclose()`.
- `async with client.channel(...)` subscribes on entry and unsubscribes on exit.
- `subscribe()` raises `ChannelJoinError` when the server rejects the join,
  `AuthorizationError` when it rejects the token or the RLS policies,
  `RealtimeTimeoutError` after `timeout` seconds (10 by default) and
  `NotConnectedError` when the connection drops first.
- A channel keeps at most `max_queued_messages` unread messages, 1000 by
  default, and drops the oldest when full.

--------------------------------

### The minimal response of an insert's execute() is None

Source: https://github.com/supabase/supabase-py/blob/main/src/postgrest/src/postgrest/request_builder.py

WriteRequestBuilder (the builder of insert()/upsert(), which by default asks for return=minimal) resolves to None on execute() since the request carries no rows back; calling select() switches the request to return=representation so execute() returns the affected rows.

```python
@dataclass(frozen=True, kw_only=True)
class WriteRequestBuilder[HttpIO: (SyncHttpIO, AsyncHttpIO)](
    CountableRequestBuilder[HttpIO, None]
):
    """The query of an `insert()` or an `upsert()`, which returns no rows
    until `select()` asks for them."""

    def select(self, *columns: str) -> QueryRequestBuilder[HttpIO]:
        """Return the rows the write affects, which it does not by default.

        Args:
            *columns: The names of the columns to return, all of them when
                none is given.

        Returns:
            The query, resolving to the affected rows. PostgREST ignores
            filters, ordering and limits on an insert, so only the shape of
            the returned rows can be changed, with `select`, `single`,
            `maybe_single`, `csv` and `explain`.
        """
        return QueryRequestBuilder(
            executor=self.executor,
            base_url=self.base_url,
            default_headers=self.default_headers,
            request=_select_returned(self.request, *columns),
        )

    @override
    def _data(self, request: PostgrestRequest, response: Response) -> None:
        _raise_for_failure(response, dry_run=request.dry_run)

    @handle_http_io
    def execute(self) -> HttpMethod[None]:
        """Execute the query.

        Returns:
            `None`, since the request carries no rows back.

        Raises:
            PostgrestAPIError: If the API raised an error.
        """
        response = yield self.request
        self._data(self.request, response)
```
