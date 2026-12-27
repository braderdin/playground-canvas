# qdrant-client — QdrantClient upsert search filter payload collection

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /qdrant/qdrant-client
- Source: Context7 MCP

### Quick start: local mode with QdrantClient

Source: https://github.com/qdrant/qdrant-client

Creates an in-memory Qdrant client, creates a collection, upserts points, and queries with a filter. Use QdrantClient(path="path/to/db") for persistence. The query returns a ScoredPoint with id=1.

```python
from qdrant_client import QdrantClient, models

# local mode: no server needed
client = QdrantClient(":memory:")  # or QdrantClient(path="path/to/db") for persistence

client.create_collection(
    collection_name="demo",
    vectors_config=models.VectorParams(size=4, distance=models.Distance.DOT),
)

client.upsert(
    collection_name="demo",
    points=[
        models.PointStruct(id=1, vector=[0.1, 0.2, 0.3, 0.4], payload={"color": "red"}),
        models.PointStruct(id=2, vector=[0.9, 0.8, 0.7, 0.6], payload={"color": "blue"}),
    ],
)

result = client.query_points(
    collection_name="demo",
    query=[0.1, 0.2, 0.3, 0.4],
    query_filter=models.Filter(
        must=[models.FieldCondition(key="color", match=models.MatchValue(value="red"))]
    ),
).points
print(result)  # ScoredPoint with id=1
```

--------------------------------

### Search with filtering condition using Filter and FieldCondition

Source: https://github.com/qdrant/qdrant-client/blob/master/README.md

Filters search results to only include points where 'rand_number' is >= 3. Uses a must condition in the filter.

```python
from qdrant_client.models import Filter, FieldCondition, Range

hits = client.query_points(
    collection_name="my_collection",
    query=query_vector,
    query_filter=Filter(
        must=[  # These conditions are required for search results
            FieldCondition(
                key='rand_number',  # Condition based on values of `rand_number` field.
                range=Range(
                    gte=3  # Select only those results where `rand_number` >= 3
                )
            )
        ]
    ),
    limit=5  # Return 5 closest points
)
```

--------------------------------

### query_points

Source: https://github.com/qdrant/qdrant-client

Searches for points in a collection using a query, filter, and search parameters. Returns a QueryResponse object.

```APIDOC
## query_points

### Description
Searches for points in a collection using a query, filter, and search parameters. Returns a QueryResponse object.

### Method
query_points

### Parameters
- `collection_name` (str) - Required - Name of the collection.
- `query` (optional) - Query to search for.
- `using` (optional) - Vector name to use.
- `prefetch` (optional) - Prefetch configuration.
- `query_filter` (optional) - Filter conditions.
- `search_params` (optional) - Search parameters.
- `limit` (int, default=10) - Maximum number of results.
- `offset` (optional) - Offset for pagination.
- `with_payload` (bool, default=True) - Whether to include payload.
- `with_vectors` (bool, default=False) - Whether to include vectors.
- `score_threshold` (optional) - Minimum score threshold.
- `timeout` (optional) - Timeout in seconds.

### Response
Returns `types.QueryResponse`.
```

--------------------------------

### upsert

Source: https://github.com/qdrant/qdrant-client

Inserts or updates points in a collection. Returns an UpdateResult object.

```APIDOC
## upsert

### Description
Inserts or updates points in a collection. Returns an UpdateResult object.

### Method
upsert

### Parameters
- `collection_name` (str) - Required - Name of the collection.
- `points` (list) - Required - List of points to upsert.
- `wait` (bool, default=False) - Whether to wait for the operation to complete.
- `timeout` (optional) - Timeout in seconds.

### Response
Returns `types.UpdateResult`.
```

--------------------------------

### Insert vectors into a collection with upsert

Source: https://github.com/qdrant/qdrant-client/blob/master/README.md

Generates 100 random 100-dimensional vectors and uploads them with payloads. Includes warnings about payload size limits and recommends using upload_collection or upload_points for efficiency.

```python
import numpy as np

from qdrant_client.models import PointStruct

vectors = np.random.rand(100, 100)
# NOTE: consider splitting the data into chunks to avoid hitting the server's payload size limit
# or use `upload_collection` or `upload_points` methods which handle this for you
# WARNING: uploading points one-by-one is not recommended due to requests overhead
client.upsert(
    collection_name="my_collection",
    points=[
        PointStruct(
            id=idx,
            vector=vector.tolist(),
            payload={"color": "red", "rand_number": idx % 10}
        )
        for idx, vector in enumerate(vectors)
    ]
)
```
