# lancedb — connect create_table vector search filter

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /lancedb/lancedb
- Source: Context7 MCP

### Rust vector search with filter and select

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/snippets/search_filter_search.mdx

Performs a vector search on a LanceDB table with a filter on category and selects specific columns including _distance. Requires a table named 'documents' with schema id, text, category, and vector. Outputs the resulting RecordBatches.

```rust
use arrow_array::types::Float32Type;
use arrow_array::{FixedSizeListArray, Int64Array, RecordBatch, RecordBatchIterator, StringArray};
use arrow_schema::{DataType, Field, Schema};
use futures::TryStreamExt;
use lancedb::query::{ExecutableQuery, QueryBase, Select};
use std::sync::Arc;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let directory = tempfile::tempdir()?;
    let db = lancedb::connect(directory.path().to_str().unwrap())
        .execute()
        .await?;
    let schema = Arc::new(Schema::new(vec![
        Field::new("id", DataType::Int64, false),
        Field::new("text", DataType::Utf8, false),
        Field::new("category", DataType::Utf8, false),
        Field::new(
            "vector",
            DataType::FixedSizeList(Arc::new(Field::new("item", DataType::Float32, true)), 2),
            true,
        ),
    ]));
    let batch = RecordBatch::try_new(
        schema.clone(),
        vec![
            Arc::new(Int64Array::from(vec![1, 2, 3])),
            Arc::new(StringArray::from(vec![
                "A puppy playing in the park",
                "A dog resting at home",
                "A guide to growing tomatoes",
            ])),
            Arc::new(StringArray::from(vec!["animals", "animals", "gardening"])),
            Arc::new(
                FixedSizeListArray::from_iter_primitive::<Float32Type, _, _>(
                    [[1.0, 0.0], [0.9, 0.1], [0.0, 1.0]]
                        .into_iter()
                        .map(|v| Some(v.into_iter().map(Some).collect::<Vec<_>>())),
                    2,
                ),
            ),
        ],
    )?;
    let reader = RecordBatchIterator::new(vec![Ok(batch)].into_iter(), schema);
    let table = db
        .create_table(
            "documents",
            Box::new(reader) as Box<dyn arrow_array::RecordBatchReader + Send>,
        )
        .execute()
        .await?;
    let query = table
        .vector_search(&[0.0_f32, 1.0])?
        .only_if("category = 'animals'")
        .select(Select::columns(&["id", "text", "category", "_distance"]))
        .limit(2);
    let rows: Vec<RecordBatch> = query.execute().await?.try_collect().await?;
    println!("{rows:?}");
    Ok(())
}

```

--------------------------------

### Filtered vector search with .where()

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/snippets/search_examples.mdx

Creates a table with sample documents and performs a vector search filtered by category, selecting specific columns and limiting results. Uses the @lancedb/lancedb package and requires a temporary directory for the database URI.

```TypeScript
const lancedb = await import("@lancedb/lancedb");
const { mkdtemp, rm } = await import("node:fs/promises");
const { tmpdir } = await import("node:os");
const { join } = await import("node:path");
const uri = await mkdtemp(join(tmpdir(), "lancedb-search-"));
try {
  const db = await lancedb.connect(uri);
  const table = await db.createTable("documents", [
    {
      id: 1,
      text: "A puppy playing in the park",
      category: "animals",
      vector: [1.0, 0.0],
    },
    {
      id: 2,
      text: "A dog resting at home",
      category: "animals",
      vector: [0.9, 0.1],
    },
    {
      id: 3,
      text: "A guide to growing tomatoes",
      category: "gardening",
      vector: [0.0, 1.0],
    },
  ]);
  const rows = await table
    .vectorSearch([0.0, 1.0])
    .where("category = 'animals'")
    .select(["id", "text", "category", "_distance"])
    .limit(2)
    .toArray();
  console.log(rows);
} finally {
  await rm(uri, { recursive: true, force: true });
}

```

--------------------------------

### Filtered vector search with prefilter

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/snippets/search_examples.mdx

Creates a table with vector data and performs a vector search filtered by category using prefilter=True, selecting id, text, category, and _distance, limited to 2 results.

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
rows = (
    table.search([0.0, 1.0])
    .where("category = 'animals'", prefilter=True)
    .select(["id", "text", "category", "_distance"])
    .limit(2)
    .to_list()
)
print(rows)

```

--------------------------------

### Pre-filtering with vector search (Python)

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/search/filtering.mdx

Applies the filter before vector search by default. The predicate is combined with the vector query.

```python
filtered_result = (
    table.search([100, 102])
    .where("(item IN ('foo', 'bar')) AND (price > 15.0)")
    .limit(3)
    .to_arrow()
)
```

--------------------------------

### Prefilter with subquery in Python

Source: https://github.com/lancedb/lancedb/blob/main/docs/web/search/filtering.mdx

Restricts vector search to keys in another table using IN (SELECT ...). Use unqualified table names; limit(1) returns the best eligible row. Requires namespace query pushdown access to table storage.

```python
matches = (
    chunks.search(query_vector)
    .where(
        "document_id IN (SELECT document_id FROM team_documents WHERE team_id = 'Team 1')"
    )
    .limit(1)
    .to_arrow()
)
```
