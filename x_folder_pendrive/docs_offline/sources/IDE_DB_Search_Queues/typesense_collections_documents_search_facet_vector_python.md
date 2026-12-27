# typesense — collections documents search facet vector python

- Category: IDE_DB_Search_Queues
- Library ID: /typesense/typesense-python
- Source: Context7 MCP

### SearchParameters

Source: https://github.com/typesense/typesense-python

A composite parameter class for searching documents. It combines all search parameter families into a single object used by search methods.

```APIDOC
## SearchParameters

### Description
A composite parameter class for searching documents. It combines all search parameter families into a single object used by search methods.

### Parameters
#### Required Parameters
- **q** (str) - Required - The query text.
- **query_by** (str) - Required - The fields to search.

#### Query Parameters
- **prefix** - Optional - Prefix matching behavior.
- **infix** - Optional - Infix matching behavior.
- **pre_segmented_query** - Optional - Whether the query is pre-segmented.
- **preset** - Optional - Preset search configuration.
- **vector_query** - Optional - Vector query parameters.
- **voice_query** - Optional - Voice query parameters.
- **stopwords** - Optional - Stopwords to ignore.
- **validate_field_names** - Optional - Whether to validate field names.

#### Filter Parameters
- **filter_by** - Optional - Filter conditions.
- **max_filter_by_candidates** - Optional - Maximum filter candidates.
- **enable_lazy_filter** - Optional - Enable lazy filtering.

#### Ranking and Sorting Parameters
- **query_by_weights** - Optional - Weights for query fields.
- **text_match_type** (Literal["max_score","max_weight"]) - Optional - Text match type.
- **sort_by** - Optional - Sorting criteria.
- **prioritize_exact_match** - Optional - Prioritize exact matches.
- **prioritize_token_position** - Optional - Prioritize token position.
- **prioritize_num_matching_fields** - Optional - Prioritize number of matching fields.
- **pinned_hits** - Optional - Pinned hits.
- **hidden_hits** - Optional - Hidden hits.
- **enable_overrides** - Optional - Enable overrides.
- **override_tags** - Optional - Override tags.
- **max_candidates** - Optional - Maximum candidates.
- **enable_synonyms** - Optional - Enable synonyms.
- **filter_curated_hits** - Optional - Filter curated hits.
- **synonym_prefix** - Optional - Synonym prefix.

#### Pagination Parameters
- **page** - Optional - Page number.
- **per_page** - Optional - Results per page.
- **offset** - Optional - Offset.
- **limit** - Optional - Limit.

#### Faceting Parameters
- **facet_by** - Optional - Fields to facet by.
- **max_facet_values** - Optional - Maximum facet values.
- **facet_query** - Optional - Facet query.
- **facet_query_num_typos** - Optional - Number of typos for facet query.
- **facet_return_parent** - Optional - Return parent facet.
- **facet_sample_percent** - Optional - Sample percentage for faceting.
- **facet_sample_threshold** - Optional - Sample threshold for faceting.
- **facet_strategy** (Literal["exhaustive","top_values","automatic"]) - Optional - Faceting strategy.

#### Grouping Parameters
- **group_by** - Optional - Fields to group by.
- **group_limit** - Optional - Group limit.
- **group_missing_values** - Optional - Include missing values in groups.

#### Results Parameters
- **include_fields** - Optional - Fields to include.
- **exclude_fields** - Optional - Fields to exclude.
- **highlight_fields** - Optional - Fields to highlight.
- **highlight_full_fields** - Optional - Full fields to highlight.
- **highlight_affix_num_tokens** - Optional - Number of tokens for highlight affix.
- **highlight_start_tag** - Optional - Start tag for highlight.
- **highlight_end_tag** - Optional - End tag for highlight.
- **enable_highlight_v1** - Optional - Enable highlight v1.
- **snippet_threshold** - Optional - Snippet threshold.
- **limit_hits** - Optional - Limit hits.
- **search_cutoff_ms** - Optional - Search cutoff in milliseconds.
- **exhaustive_search** - Optional - Exhaustive search.

#### Typo Tolerance Parameters
- **num_typos** - Optional - Number of typos allowed.
- **min_len_1typo** - Optional - Minimum length for 1 typo.
- **min_len_2typo** - Optional - Minimum length for 2 typos.
- **split_join_tokens** (Literal["off","fallback","always"]) - Optional - Split/join tokens behavior.
- **typo_tokens_threshold** - Optional - Typo tokens threshold.
- **drop_tokens_threshold** - Optional - Drop tokens threshold.
- **drop_tokens_mode** (Literal["right_to_left","left_to_right","both_sides:3"]) - Optional - Drop tokens mode.
- **enable_typos_for_numerical_tokens** - Optional - Enable typos for numerical tokens.
- **enable_typos_for_alpha_numerical_tokens** - Optional - Enable typos for alphanumerical tokens.
- **synonym_num_typos** - Optional - Number of typos for synonyms.

#### Caching Parameters
- **use_cache** - Optional - Use cache.
- **cache_ttl** - Optional - Cache TTL.

#### NL Language Parameters
- **nl_query_prompt_cache_ttl** - Optional - NL query prompt cache TTL.
- **nl_query** - Optional - NL query.
- **nl_model_id** - Optional - NL model ID.
- **nl_query_debug** - Optional - NL query debug.

#### Conversation Parameters
- **conversation** (bool) - Optional - Enable conversation.
- **conversation_model_id** (str) - Optional - Conversation model ID.
- **conversation_id** (str) - Optional - Conversation ID.
- **conversation_stream** (bool) - Optional - Stream conversation.
- **stream_config** (Union[StreamConfig[Any], StreamConfigBuilder[Any]]) - Optional - Stream configuration (client-side only, not sent to server).

### Usage
Used by: `AsyncDocuments.search`, `AsyncDocuments.search_stream`.
```

--------------------------------

### AsyncDocuments.search

Source: https://github.com/typesense/typesense-python

Search for documents in the collection. With conversation_stream enabled, the LLM's answer is streamed and the stream_config callbacks run as it arrives; to iterate over the answer instead, use search_stream.

```APIDOC
## AsyncDocuments.search

### Description
Search for documents in the collection. With `conversation_stream` enabled, the LLM's answer is streamed and the `stream_config` callbacks run as it arrives; to iterate over the answer instead, use `search_stream`.

### Method
async def search(self, search_parameters: SearchParameters) -> SearchResponse[TDoc]

### Parameters
- `search_parameters` (SearchParameters) - Required - `q`, `query_by`, plus query/filter/faceting/ranking/pagination/conversation parameters (see [types.md](../types.md#searchparameters)).

### Returns
`SearchResponse[TDoc]` — hits, facet counts, page info, and an optional `conversation` for conversational search.

### Request Example
```python
response = await client.collections["books"].documents.search({
    "q": "hunger",
    "query_by": "title",
    "sort_by": "ratings_count:desc",
    "facet_by": "authors",
})
for hit in response["hits"]:
    print(hit["document"]["title"])
```
```

--------------------------------

### Sync client: create collection, index document, and search

Source: https://github.com/typesense/typesense-python

Initializes the Typesense client with an API key and local node, creates a 'books' collection with facets and a default sorting field, indexes a document, and runs a search. Requires a running Typesense server on localhost:8108.

```python
import typesense

client = typesense.Client({
    "api_key": "abcd",
    "nodes": [{"host": "localhost", "port": "8108", "protocol": "http"}],
    "connection_timeout_seconds": 2,
})

# Create a collection
client.collections.create({
    "name": "books",
    "fields": [
        {"name": "title", "type": "string"},
        {"name": "authors", "type": "string[]", "facet": True},
        {"name": "ratings_count", "type": "int32"},
    ],
    "default_sorting_field": "ratings_count",
})

# Index a document and search
client.collections["books"].documents.create(
    {"id": "1", "title": "The Hunger Games", "authors": ["Suzanne Collins"], "ratings_count": 4780653}
)
print(client.collections["books"].documents.search({"q": "hunger", "query_by": "title"}))
```

--------------------------------

### AsyncDocuments.search usage example

Source: https://github.com/typesense/typesense-python

Searches the 'books' collection with query 'hunger', sorts by ratings_count descending, facets by authors, and prints each hit's title. The response includes hits, facet counts, page info, and optional conversation.

```python
response = await client.collections["books"].documents.search({
    "q": "hunger",
    "query_by": "title",
    "sort_by": "ratings_count:desc",
    "facet_by": "authors",
})
for hit in response["hits"]:
    print(hit["document"]["title"])
```

--------------------------------

### GET /collections/{c}/documents/search

Source: https://github.com/typesense/typesense-python

Searches documents in a collection. The query parameters are stringified SearchParameters. Supports streaming with conversation_stream=true and SSE.

```APIDOC
## GET /collections/{c}/documents/search

### Description
Searches documents in a collection.

### Method
GET

### Endpoint
/collections/{c}/documents/search

### Parameters
#### Path Parameters
- c (string) - Required - The collection name.

#### Query Parameters
- SearchParameters (stringified) - Required - The search parameters as a stringified JSON.
- conversation_stream (boolean) - Optional - If true, enables streaming (SSE).

#### Headers
- Accept (string) - Optional - text/event-stream for streaming.

### Response
#### Success Response (200)
- SearchResponse[TDoc] - The search results.

### Client Method
`documents.search()`, `documents.search_stream()`
```
