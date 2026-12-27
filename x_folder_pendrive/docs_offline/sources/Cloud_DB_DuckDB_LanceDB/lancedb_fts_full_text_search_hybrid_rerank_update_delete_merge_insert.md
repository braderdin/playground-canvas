# lancedb — fts full text search hybrid rerank update delete merge_insert

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /lancedb/lancedb
- Source: Context7 MCP

### Async merge_insert upsert

Source: https://github.com/lancedb/lancedb/blob/main/python/python/tests/test_table.py

Async upsert with merge_insert: rows already present on the join key `id` are updated (when_matched_update_all) and new rows are inserted (when_not_matched_insert_all) in a single transaction, executed asynchronously on an AsyncTable.

```python
    result = await (
        table.merge_insert("id")
        .when_matched_update_all()
        .when_not_matched_insert_all()
        .execute(pd.DataFrame({"id": ["b", "c"], "n": [20, 30]}))
    )
```

--------------------------------

### Hybrid search with RRF reranker

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/snippets/search_examples.mdx

Creates a table with vector data, creates an FTS index on 'text', and performs a hybrid search combining vector and text queries, reranked with RRFReranker.

```python
table = db.create_table(
    "documents",
    [
        {
            "id": 1,
            "text": "A puppy playing in the park",
            "category": "animals",
            "vector": [1.0, 0.0],
        },
        {
            "id": 2,
            "text": "A dog resting at home",
            "category": "animals",
            "vector": [0.9, 0.1],
        },
        {
            "id": 3,
            "text": "A guide to growing tomatoes",
            "category": "gardening",
            "vector": [0.0, 1.0],
        },
    ],
)
from lancedb.rerankers import RRFReranker

table.create_index("text", config=FTS())
rows = (
    table.search(
        query_type="hybrid", vector_column_name="vector", fts_columns="text"
    )
    .vector([1.0, 0.0])
    .text("puppy")
    .rerank(RRFReranker())
    .limit(2)
    .to_list()
)
print(rows)

```

--------------------------------

### RRFReranker

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/reranking/index.mdx

Reciprocal Rank Fusion (RRF) is a model-free reranker that merges ranked result lists by rank position. It is the default reranker for LanceDB hybrid search and supports hybrid and multi-vector reranking.

```APIDOC
## RRFReranker

### Description
Reciprocal Rank Fusion (RRF) is a model-free way to merge several ranked result lists into a single ordering. It scores every document with the formula `1 / (rank + K)`, sums contributions across lists, and re-sorts by total. It is the default reranker for LanceDB hybrid search.

### Constructor Arguments
- **K** (int) - Optional - Default: `60` - A constant used in the RRF formula. Larger values reduce the difference in contribution between nearby rank positions. Must be greater than 0.
- **return_score** (str) - Optional - Default: `"relevance"` - Options are "relevance" or "all". If "relevance", returns only `_relevance_score`. If "all", returns all scores from vector and FTS search along with the relevance score.

### Usage Notes
- Supported query types: hybrid search and multi-vector reranking.
- Calling `rerank_vector` or `rerank_fts` on an `RRFReranker` raises `NotImplementedError`.
- For multi-vector reranking, every input result set must include the `_rowid` column; add `.with_row_id(True)` to each `table.search(...)` call before reranking, otherwise a `ValueError` is raised.
- In TypeScript, construct with `await RRFReranker.create(k)` before passing to `.rerank(...)`.

### Supported Scores for Hybrid Search
- **relevance** - Supported - Keeps `_relevance_score` as the score column alongside selected data columns.
- **all** - Supported - Returned rows have vector (`_distance`) and FTS (`_score`) along with Hybrid Search score (`_relevance_score`).
```

--------------------------------

### Evaluate relevance, latency and cost > Reranking strategies

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/reranking/index.mdx

Compare these approaches:

- **Rank fusion:** RRF and MRR combine rank positions from multiple result lists.
- **Score blending:** linear combination mixes normalized vector and text scores.
- **Model-based reranking:** a model scores each query-document pair.

Hybrid search uses RRF by default. You do not need to call `rerank()` to select
it. Pass a reranker when you want a different algorithm or configuration.

By default, rerankers return `_relevance_score`. Pass `return_score="all"` when a reranker
supports it, and you also need the original vector or FTS scores for debugging.
Evaluation code can rely on returned rows being ordered by descending `_relevance_score`. Empty
reranked result sets still include the `_relevance_score` column.

The synchronous Python hybrid `rerank(...)` method also accepts a `normalize` argument that controls how the raw
vector and FTS scores are made comparable before reranking:

- `normalize="score"` (the default); normalizes the raw vector and FTS scores directly.
- `normalize="rank"`; converts each result list to ranks first, then normalizes.

Normalization matters for algorithms that use raw scores, such as linear
combination. RRF uses rank positions instead. Compare normalization settings
only when the chosen reranker uses those scores.

For score-based evaluation, the main built-in knobs are:

- `RRFReranker(K=60)`: rank fusion with a positive smoothing constant.
- `MRRReranker(weight_vector=0.5, weight_fts=0.5)`: weighted reciprocal rank fusion where the weights must sum to `1.0`.
- `LinearCombinationReranker(weight=0.7, fill=1.0)`: blends vector and FTS scores directly; `fill` controls how strongly to penalize a result missing from one side.

A result on one dataset does not establish which reranker will work best on
another. Include representative queries and measure both retrieval quality
and ranking quality.

--------------------------------

### Python: Write Workflow with Add, Update, Merge, Delete

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/snippets/ingestion_examples.mdx

Demonstrates a full write workflow: create table, add rows, update with values and SQL, merge insert, search, and delete. The example prints the rows after deletion.

```python
from tempfile import TemporaryDirectory

import lancedb

with TemporaryDirectory(prefix="lancedb-ingestion-") as uri:
    db = lancedb.connect(uri)
    table = db.create_table(
        "users",
        [
            {"id": 1, "name": "Alice", "login_count": 10},
            {"id": 2, "name": "Bob", "login_count": 20},
        ],
    )
    table.add([{"id": 3, "name": "Charlie", "login_count": 5}])
    table.update(where="id = 2", values={"name": "Bobby"})
    table.update(where="id = 2", values_sql={"login_count": "login_count + 1"})
    (
        table.merge_insert("id")
        .when_matched_update_all()
        .when_not_matched_insert_all()
        .execute(
            [
                {"id": 3, "name": "Charlie", "login_count": 6},
                {"id": 4, "name": "Dana", "login_count": 1},
            ]
        )
    )
    print("Rows selected for deletion:", table.search().where("id = 4").to_list())
    table.delete("id = 4")
    rows = sorted(table.search().to_list(), key=lambda row: row["id"])
    print(rows)

```
