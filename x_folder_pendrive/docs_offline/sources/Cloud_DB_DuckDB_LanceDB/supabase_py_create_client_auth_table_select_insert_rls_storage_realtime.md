# supabase-py — create_client auth table select insert rls storage realtime

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /supabase/supabase-py
- Source: Context7 MCP

### Basic CRUD operations on a table

Source: https://github.com/supabase/supabase-py/blob/main/src/supabase/README.md

Shows insert, upsert, select, update, and delete operations using the table builder. Each builder method returns a new query, so a base query can be reused. An update or delete without a filter raises ValueError; call all() to affect every row on purpose.

```python
countries = supabase.table("countries")

countries.insert({"name": "Germany"}).execute()
countries.upsert({"name": "Germany", "capital": "Berlin"}).execute()
response = countries.select("*").eq("continent", "Europe").execute()
countries.update({"capital": "Berlin"}).eq("id", 1).execute()
countries.delete().eq("id", 1).execute()
```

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

--------------------------------

### Realtime: Subscribe to Channel Messages with AsyncClient

Source: https://github.com/supabase/supabase-py/blob/main/src/supabase/README.md

Uses AsyncClient to connect to a realtime channel and iterate over messages, handling BroadcastMessage payloads.

```python
import os

from supabase import BroadcastMessage, create_async_client

async with create_async_client(
    os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"]
) as client:
    async with client.realtime.channel("room") as channel:
        async for message in channel.messages():
            if isinstance(message, BroadcastMessage):
                print(message.payload)
```

--------------------------------

### Table select filters and pagination: filter, eq, is_ (null), in_, range

Source: https://github.com/supabase/supabase-py/blob/main/src/postgrest/src/postgrest/request_builder.py

`BaseFilterRequestBuilder` and `BaseSelectRequestBuilder` in postgrest implement the filters usable on table `select` queries: `filter()` with any operator, `eq()` for equality, `is_()` for `IS` (e.g. `is_(column, None)` for a null check), `in_()` for membership, and `range(start, end)` for pagination (implemented as offset + limit). These directly answer the "table select eq is_ null filter in_ range pagination" part of the query.

```python
    def filter(
        self: Self, column: str, operator: FilterOperator | str, criteria: Any
    ) -> Self:
        """Apply filters on a query.

        Args:
            column: The name of the column to apply a filter on, or a JSON
                path such as `data->>key`, where an integer is an array index
                and a key in double quotes, such as `data->>"0"`, is a text key
            operator: The operator to use while filtering. A `FilterOperator` member,
                or a string for an operator it does not list, such as `match`
            criteria: The value to filter by

        Returns:
            A copy of this query with the filter added.
        """
        if self.negate_next:
            operator = f"not.{operator}"
        key = _sanitize_column(column)
        val = f"{operator}.{_serialize_filter_value(criteria)}"
        request = replace(
            self.request,
            query=self.request.query.set(key, val),
            filter_required_by=self.request.filter_required_by
            if _filters_embedded_resource(key)
            else None,
        )
        return replace(self, negate_next=False, request=request)

    def eq(self: Self, column: str, value: Any) -> Self:
        """An 'equal to' filter.

        Args:
            column: The name of the column to apply a filter on
            value: The value to filter by

        Returns:
            A copy of this query with the filter added.
        """
        return self.filter(column, FilterOperator.EQ, value)

# ...

    def is_(self: Self, column: str, value: Any) -> Self:
        """An 'is' filter

        Args:
            column: The name of the column to apply a filter on
            value: The value to filter by

        Returns:
            A copy of this query with the filter added.
        """
        return self.filter(column, FilterOperator.IS, value)

# ...

    def in_(self: Self, column: str, values: Iterable[FilterValue]) -> Self:
        stringified_values = ",".join(
            sanitize_param(_serialize_filter_value(value))
            for value in _in_members(values)
        )
        return self.filter(column, FilterOperator.IN, f"({stringified_values})")

# ...

    @overload
    def range(
        self: Self, start: int, end: int, *, referenced_table: str | None = None
    ) -> Self: ...
    @overload
    @deprecated("foreign_table is renamed to referenced_table, a keyword argument")
    def range(self: Self, start: int, end: int, foreign_table: str) -> Self: ...
    def range(
        self: Self,
        start: int,
        end: int,
        foreign_table: str | None = None,
        *,
        referenced_table: str | None = None,
    ) -> Self:
        """Limit the result to the rows from `start` to `end`, both included
        and counted from zero.

        Args:
            start: The index of the first row
            end: The index of the last row
            foreign_table: Deprecated, use `referenced_table`
            referenced_table: The embedded table whose rows are limited,
                instead of the table of the query

        Returns:
            A copy of this query with the range set.
        """
        referenced_table = _renamed(
            "foreign_table", foreign_table, "referenced_table", referenced_table
        )
        return self.offset(start, referenced_table=referenced_table).limit(
            end - start + 1, referenced_table=referenced_table
        )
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
