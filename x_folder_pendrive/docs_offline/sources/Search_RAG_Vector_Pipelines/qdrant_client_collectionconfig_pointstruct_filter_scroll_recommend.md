# qdrant-client — CollectionConfig PointStruct filter scroll recommend

- Category: Search_RAG_Vector_Pipelines
- Library ID: /qdrant/qdrant-client
- Source: Context7 MCP

### scroll

Source: https://github.com/qdrant/qdrant-client

Scrolls over all (matching) points in the collection. This method provides a way to iterate over all stored points with some optional filtering condition, returning points sorted by id in ascending order.

```APIDOC
## scroll

### Description
Scroll over all (matching) points in the collection. This method provides a way to iterate over all stored points with some optional filtering condition. Scroll does not apply any similarity estimations; it will return points sorted by id in ascending order.

### Method
scroll

### Parameters
- **collection_name** (str) - Required - Name of the collection
- **scroll_filter** (types.Filter | None) - Optional - If provided — only return points satisfying this condition
- **limit** (int) - Optional - Max number of points to return
- **order_by** (types.OrderBy | None) - Optional - Order the records by a payload field. If None — order by id
- **offset** (types.PointId | None) - Optional - If provided — skip points with ids less than the given offset
- **with_payload** (types.WithPayloadInterface) - Optional - Specify which stored payload should be attached to the result (True/False/list of fields/PayloadSelector)
- **with_vectors** (types.WithVector) - Optional - Specify whether to attach stored vectors to the result
- **consistency** (types.ReadConsistency | None) - Optional - Read consistency of the search
- **shard_key_selector** (types.ShardKeySelector | None) - Optional - Which shards should be queried
- **timeout** (int | None) - Optional - Overrides global timeout, in seconds

### Response
Returns: a pair (points, next_page_offset). next_page_offset is None if the last page was reached; otherwise pass it back as offset to continue.

### Request Example
```python
records, next_offset = client.scroll(
    collection_name="demo",
    scroll_filter=models.Filter(must=[models.FieldCondition(key="color", match=models.MatchValue(value="red"))]),
    limit=50,
)
while next_offset is not None:
    batch, next_offset = client.scroll("demo", offset=next_offset, limit=50)
    records += batch
```
```

--------------------------------

### scroll — main entry point

Source: https://github.com/qdrant/qdrant-client

Scroll over all (matching) points in the collection. This method provides a way to iterate over all stored points with some optional filtering condition. Scroll does not apply any similarity estimations; it will return points sorted by id in ascending order.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| collection_name | `str` | — | Name of the collection |
| scroll_filter | `types.Filter \| None` | `None` | If provided — only return points satisfying this condition |
| limit | `int` | `10` | Max number of points to return |
| order_by | `types.OrderBy \| None` | `None` | Order the records by a payload field. If `None` — order by id |
| offset | `types.PointId \| None` | `None` | If provided — skip points with ids less than the given `offset` |
| with_payload | `types.WithPayloadInterface` | `True` | Specify which stored payload should be attached to the result (`True`/`False`/list of fields/`PayloadSelector`) |
| with_vectors | `types.WithVector` | `False` | Specify whether to attach stored vectors to the result |
| consistency | `types.ReadConsistency \| None` | `None` | Read consistency of the search |
| shard_key_selector | `types.ShardKeySelector \| None` | `None` | Which shards should be queried |
| timeout | `int \| None` | `None` | Overrides global timeout, in seconds |

Returns: a pair `(points, next_page_offset)`. `next_page_offset` is `None` if the last page was reached; otherwise pass it back as `offset` to continue.

Example:

```python
records, next_offset = client.scroll(
    collection_name="demo",
    scroll_filter=models.Filter(must=[models.FieldCondition(key="color", match=models.MatchValue(value="red"))]),
    limit=50,
)
while next_offset is not None:
    batch, next_offset = client.scroll("demo", offset=next_offset, limit=50)
    records += batch
```

--------------------------------

### scroll method signature

Source: https://github.com/qdrant/qdrant-client

Defines the scroll method that iterates over all matching points in the collection, returning points sorted by id in ascending order. Parameters include collection_name, scroll_filter, limit, order_by, offset, with_payload, with_vectors, consistency, shard_key_selector, and timeout. Returns a tuple of (points, next_page_offset); next_page_offset is None when the last page is reached.

```python
def scroll(
    self,
    collection_name: str,
    scroll_filter: types.Filter | None = None,
    limit: int = 10,
    order_by: types.OrderBy | None = None,
    offset: types.PointId | None = None,
    with_payload: types.WithPayloadInterface = True,
    with_vectors: types.WithVector = False,
    consistency: types.ReadConsistency | None = None,
    shard_key_selector: types.ShardKeySelector | None = None,
    timeout: int | None = None,
    **kwargs: Any,
) -> tuple[list[types.Record], types.PointId | None]
```

--------------------------------

### QdrantClient.scroll — read points with with_vectors=False, with_payload field list, and offset

Source: https://github.com/qdrant/qdrant-client/blob/master/qdrant_client/qdrant_client.py

The scroll method signature and docstring directly document the parameters the user asked about: with_vectors (False by default to omit vectors), with_payload (a list of strings to include only specified payload fields), and offset (skip points with ids less than the given offset). It returns a list of points plus an optional offset for the next scroll request, enabling pagination over all points.

```python
    def scroll(
        self,
        collection_name: str,
        scroll_filter: types.Filter | None = None,
        limit: int = 10,
        order_by: types.OrderBy | None = None,
        offset: types.PointId | None = None,
        with_payload: types.WithPayloadInterface = True,
        with_vectors: types.WithVector = False,
        consistency: types.ReadConsistency | None = None,
        shard_key_selector: types.ShardKeySelector | None = None,
        timeout: int | None = None,
        **kwargs: Any,
    ) -> tuple[list[types.Record], types.PointId | None]:
        """Scroll over all (matching) points in the collection.

        This method provides a way to iterate over all stored points with some optional filtering condition.
        Scroll does not apply any similarity estimations, it will return points sorted by id in ascending order.

        Args:
            collection_name: Name of the collection
            scroll_filter: If provided - only returns points matching filtering conditions
            limit: How many points to return
            order_by: Order the records by a payload key. If `None` - order by id
            offset: If provided - skip points with ids less than given `offset`
            with_payload:
                - Specify which stored payload should be attached to the result.
                - If `True` - attach all payload
                - If `False` - do not attach any payload
                - If List of string - include only specified fields
                - If `PayloadSelector` - use explicit rules
            with_vectors:
                - If `True` - Attach stored vector to the search result.
                - If `False` (default) - Do not attach vector.
                - If List of string - include only specified fields
            consistency:
                Read consistency of the search. Defines how many replicas should be queried before returning the result. Values:

                - int - number of replicas to query, values should present in all queried replicas
                - 'majority' - query all replicas, but return values present in the majority of replicas
                - 'quorum' - query the majority of replicas, return values present in all of them
                - 'all' - query all replicas, and return values present in all replicas

            shard_key_selector:
                This parameter allows to specify which shards should be queried.
                If `None` - query all shards. Only works for collections with `custom` sharding method.

            timeout:
                Overrides global timeout for this operation. Unit is seconds.

        Returns:
            A pair of (List of points) and (optional offset for the next scroll request).
            If next page offset is `None` - there is no more points in the collection to scroll.
        """
        assert len(kwargs) == 0, f"Unknown arguments: {list(kwargs.keys())}"

        return self._client.scroll(
            collection_name=collection_name,
            scroll_filter=scroll_filter,
            limit=limit,
            order_by=order_by,
            offset=offset,
            with_payload=with_payload,
            with_vectors=with_vectors,
            consistency=consistency,
            shard_key_selector=shard_key_selector,
            timeout=timeout,
            **kwargs,
        )
```

--------------------------------

### scroll usage example

Source: https://github.com/qdrant/qdrant-client

Shows how to paginate through all points in a collection using scroll. The example filters by a payload field (color equals 'red') and continues fetching batches until next_offset is None, accumulating records.

```python
records, next_offset = client.scroll(
    collection_name="demo",
    scroll_filter=models.Filter(must=[models.FieldCondition(key="color", match=models.MatchValue(value="red"))]),
    limit=50,
)
while next_offset is not None:
    batch, next_offset = client.scroll("demo", offset=next_offset, limit=50)
    records += batch
```
