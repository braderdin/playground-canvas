# chromadb — embedding function collection upsert metadata filter query

- Category: Search_RAG_Vector_Pipelines
- Library ID: /websites/deepwiki_chroma-core_chroma
- Source: Context7 MCP

### Collection.upsert(args)

Source: https://deepwiki.com/chroma-core/chroma/2.4-javascript-client

Updates existing records or adds them if they don't exist. Combines add and update functionality.

```APIDOC
## Collection.upsert(args)

### Description
Updates existing records or adds them if they don't exist.

### Method
upsert

### Parameters
- **args** (object) - Required - Object containing IDs, embeddings, metadata, and documents.

```

--------------------------------

### Collection API > Key Collection Methods

Source: https://deepwiki.com/chroma-core/chroma/2.1-python-client-api

| Method | Description | Source |
| --- | --- | --- |
| `add()` | Adds records (IDs, embeddings, metadatas, documents) to the collection. | chromadb/api/models/Collection.py96-145 |
| `get()` | Retrieves records based on IDs or metadata filters (`where`). | chromadb/api/models/Collection.py147-192 |
| `query()` | Performs a K-Nearest Neighbor (KNN) search. | chromadb/api/models/Collection.py246-310 |
| `upsert()` | Updates existing records or adds new ones if the ID is not found. | chromadb/api/models/Collection.py350-399 |
| `delete()` | Removes records matching the provided IDs or filters. | chromadb/api/models/Collection.py448-479 |
| `count()` | Returns the total number of records in the collection. | chromadb/api/models/Collection.py61-78 |

--------------------------------

### Collection.query(args)

Source: https://deepwiki.com/chroma-core/chroma/2.4-javascript-client

Performs similarity search using query embeddings or text. Returns matching records with similarity scores.

```APIDOC
## Collection.query(args)

### Description
Performs similarity search using query embeddings or text.

### Method
query

### Parameters
- **args** (object) - Required - Object containing query embeddings or text, and optional filters.

```

--------------------------------

### Core Classes and Interfaces > Collection

Source: https://deepwiki.com/chroma-core/chroma/2.4-javascript-client

| Method | Description | Source |
| --- | --- | --- |
| `add(args)` | Adds new records (IDs, embeddings, metadata, documents) to the collection. | clients/new-js/packages/chromadb/src/collection.ts174-185 |
| `query(args)` | Performs similarity search using query embeddings or text. | clients/new-js/packages/chromadb/src/collection.ts218-230 |
| `get(args)` | Retrieves records by ID or using `where` filters. | clients/new-js/packages/chromadb/src/collection.ts192-205 |
| `upsert(args)` | Updates existing records or adds them if they don't exist. | clients/new-js/packages/chromadb/src/collection.ts262-273 |
| `count()` | Returns the total number of records in the collection. | clients/new-js/packages/chromadb/src/collection.ts161-169 |

--------------------------------

### Query Execution Pipeline

Source: https://deepwiki.com/chroma-core/chroma/5.3-query-service

All queries follow a common execution pattern coordinated by orchestrators. A typical KNN query flow involves:

**Key Execution Phases:**

1. **Filter Phase**: Uses `KnnFilterOrchestrator` to apply metadata filters and fetch recent logs from the WAL.
2. **KNN Phase**: Executes vector similarity search on filtered records (using HNSW, SPANN, or brute-force).
3. **Projection Phase**: Uses `ProjectionOperator` to fetch requested fields like documents, metadata, and embeddings.
