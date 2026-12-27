# meilisearch — index add_documents search filter typo tolerance

- Category: IDE_DB_Search_Queues
- Library ID: /meilisearch/documentation
- Source: Context7 MCP

### Update Typo Tolerance

Source: https://github.com/meilisearch/documentation/blob/main/snippets/generated-code-samples/code_samples_update_typo_tolerance_1.mdx

Updates the typo tolerance settings for an index. This operation is asynchronous and returns a task.

```APIDOC
## [PATCH] /indexes/books/settings/typo-tolerance

### Description
Updates the typo tolerance settings for the specified index.

### Method
PATCH

### Endpoint
`/indexes/books/settings/typo-tolerance`

### Parameters
#### Request Body
- **minWordSizeForTypos** (object) - Optional - Contains `oneTypo` and `twoTypos` integers specifying the minimum word size for one and two typos.
- **disableOnAttributes** (array of strings) - Optional - List of attributes where typo tolerance is disabled.

### Response
#### Success Response (202 Accepted)
Returns a task object with details about the update operation.

### Request Example
```json
{
  "minWordSizeForTypos": {
    "oneTypo": 4,
    "twoTypos": 10
  },
  "disableOnAttributes": ["title"]
}
```
```

--------------------------------

### Update index settings before adding documents (CLI, cURL, JS, Python, PHP, Java, Ruby, Go, C#, Rust, Swift, Dart)

Source: https://github.com/meilisearch/documentation/blob/main/getting_started/good_practices.mdx

Configure searchable, filterable, and sortable attributes before indexing to avoid full reindex. Use the updateSettings API or CLI command. The settings update is asynchronous; wait for the task to complete before adding documents.

```bash
meili settings update \
  --project-url MEILISEARCH_URL --project-api-key API_KEY \
  --index movies \
  --searchable-attributes title,overview \
  --filterable-attributes genre,release_year \
  --sortable-attributes release_year,rating
```

```bash
curl \
  -X PATCH 'MEILISEARCH_URL/indexes/movies/settings' \
  -H 'Authorization: Bearer API_KEY' \
  -H 'Content-Type: application/json' \
  --data-binary '{
    "searchableAttributes": ["title", "overview"],
    "filterableAttributes": ["genre", "release_year"],
    "sortableAttributes": ["release_year", "rating"]
  }'
```

```javascript
client.index('movies').updateSettings({
  searchableAttributes: ['title', 'overview'],
  filterableAttributes: ['genre', 'release_year'],
  sortableAttributes: ['release_year', 'rating']
})
```

```python
client.index('movies').update_settings({
  'searchableAttributes': ['title', 'overview'],
  'filterableAttributes': ['genre', 'release_year'],
  'sortableAttributes': ['release_year', 'rating']
})
```

```php
$client->index('movies')->updateSettings([
  'searchableAttributes' => ['title', 'overview'],
  'filterableAttributes' => ['genre', 'release_year'],
  'sortableAttributes' => ['release_year', 'rating']
]);
```

```java
Settings settings = new Settings();
settings.setSearchableAttributes(new String[] {"title", "overview"});
settings.setFilterableAttributes(new String[] {"genre", "release_year"});
settings.setSortableAttributes(new String[] {"release_year", "rating"});
client.index("movies").updateSettings(settings);
```

```ruby
client.index('movies').update_settings(
  searchable_attributes: ['title', 'overview'],
  filterable_attributes: ['genre', 'release_year'],
  sortable_attributes: ['release_year', 'rating']
)
```

```go
client.Index("movies").UpdateSettings(context.Background(), &meilisearch.Settings{
  SearchableAttributes: []string{"title", "overview"},
  FilterableAttributes: []string{"genre", "release_year"},
  SortableAttributes:   []string{"release_year", "rating"},
})
```

```csharp
var settings = new Settings
{
    SearchableAttributes = new[] { "title", "overview" },
    FilterableAttributes = new FilterableAttribute[] { "genre", "release_year" },
    SortableAttributes = new[] { "release_year", "rating" }
};
await client.Index("movies").UpdateSettingsAsync(settings);
```

```rust
let settings = Settings::new()
  .with_searchable_attributes(["title", "overview"])
  .with_filterable_attributes(["genre", "release_year"])
  .with_sortable_attributes(["release_year", "rating"]);

let task: TaskInfo = client
  .index("movies")
  .set_settings(&settings)
  .await
  .unwrap();
```

```swift
let settings = Setting(
    searchableAttributes: ["title", "overview"],
    filterableAttributes: ["genre", "release_year"],
    sortableAttributes: ["release_year", "rating"]
)
client.index("movies").updateSettings(settings) { (result) in
    switch result {
    case .success(let task):
        print(task)
    case .failure(let error):
        print(error)
    }
}
```

```dart
await client.index('movies').updateSettings(
      IndexSettings(
        searchableAttributes: ['title', 'overview'],
        filterableAttributes: ['genre', 'release_year'],
        sortableAttributes: ['release_year', 'rating'],
      ),
    );
```

--------------------------------

### Add documents to an index (Python)

Source: https://github.com/meilisearch/documentation/blob/main/capabilities/indexing/tasks_and_batches/monitor_tasks.mdx

Use the Meilisearch Python client to add documents from a JSON file to the 'movies' index. Requires a pre-initialized client.

```python
import json

json_file = open('movies.json', encoding='utf-8')
movies = json.load(json_file)
client.index('movies').add_documents(movies)
```

--------------------------------

### POST /indexes/{index_uid}/documents

Source: https://github.com/meilisearch/documentation/blob/main/capabilities/indexing/getting_started.mdx

Add or replace documents in a Meilisearch index. This endpoint accepts an array of documents in JSON format and returns a task object.

```APIDOC
## [POST] /indexes/{index_uid}/documents

### Description
Add or replace documents in a Meilisearch index. This endpoint accepts an array of documents in JSON format and returns a task object.

### Method
POST

### Endpoint
/indexes/{index_uid}/documents

### Parameters
#### Path Parameters
- **index_uid** (string) - Required - The unique identifier of the index.

#### Request Body
- **documents** (array) - Required - An array of documents to add or replace.

### Response
#### Success Response (202)
- **taskUid** (integer) - The task identifier.

### Request Example
```json
[
  {
    "id": 287947,
    "title": "Shazam",
    "poster": "https://image.tmdb.org/t/p/w1280/xnopI5Xtky18MPhK40cZAGAOVeV.jpg",
    "overview": "A boy is given the ability to become an adult superhero in times of need with a single magic word.",
    "release_date": "2019-03-23"
  }
]
```

### Response Example
```json
{
  "taskUid": 1,
  "indexUid": "movies",
  "status": "enqueued",
  "type": "documentAdditionOrUpdate",
  "enqueuedAt": "2021-08-11T09:25:53.000000Z"
}
```
```

--------------------------------

### POST /indexes/:index_uid/documents

Source: https://github.com/meilisearch/documentation/blob/main/capabilities/indexing/how_to/add_and_update_documents.mdx

Add or replace documents in an index. Sending an array of documents in a single request processes them as one batch task.

```APIDOC
## POST /indexes/:index_uid/documents

### Description
Add or replace documents in an index. Sending an array of documents in a single request processes them as one batch task.

### Method
POST

### Endpoint
/indexes/:index_uid/documents

### Request Body
- **documents** (array) - Required - Array of documents to add or replace

### Response
#### Success Response (202)
- **task** (object) - Task information for the batch operation

### Request Example
```json
[
  { "id": 1, "title": "Movie One" },
  { "id": 2, "title": "Movie Two" },
  { "id": 3, "title": "Movie Three" }
]
```
```
