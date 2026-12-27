# rank-bm25 — bm25okapi tokenize get scores

- Category: AI_Inference_Hybrid_Search
- Library ID: /dorianbrown/rank_bm25
- Source: Context7 MCP

### Basic BM25Okapi usage

Source: https://github.com/dorianbrown/rank_bm25/blob/master/_autodocs/api-reference/bm25okapi.md

Shows how to create a BM25Okapi instance from a tokenized corpus, score a query, and retrieve the top document. The output shows scores and the top result.

```python
from rank_bm25 import BM25Okapi

corpus = [
    "Hello there good man!",
    "It is quite windy in London",
    "How is the weather today?",
]
tokenized_corpus = [doc.split(" ") for doc in corpus]

bm25 = BM25Okapi(tokenized_corpus)

query = "windy London".split(" ")

scores = bm25.get_scores(query)
print(scores)
# array([0.        , 0.93729472, 0.        ])

print(bm25.get_top_n(query, corpus, n=1))
# ['It is quite windy in London']
```

--------------------------------

### Usage

Source: https://github.com/dorianbrown/rank_bm25/blob/master/_autodocs/api-reference/bm25okapi.md

Basic usage:

```python
from rank_bm25 import BM25Okapi

corpus = [
    "Hello there good man!",
    "It is quite windy in London",
    "How is the weather today?",
]
tokenized_corpus = [doc.split(" ") for doc in corpus]

bm25 = BM25Okapi(tokenized_corpus)

query = "windy London".split(" ")

scores = bm25.get_scores(query)
print(scores)
# array([0.        , 0.93729472, 0.        ])

print(bm25.get_top_n(query, corpus, n=1))
# ['It is quite windy in London']
```

--------------------------------

### Rank-BM25: A two line search engine > Usage > Ranking of documents

Source: https://github.com/dorianbrown/rank_bm25/blob/master/README.md

### Ranking of documents

Now that we've created our document indexes, we can give it queries and see which documents are the most relevant:
```python
query = "windy London"
tokenized_query = query.split(" ")

doc_scores = bm25.get_scores(tokenized_query)
# array([0.        , 0.93729472, 0.        ])
```
Good to note that we also need to tokenize our query, and apply the same preprocessing steps we did to the documents in order to have an apples-to-apples comparison

Instead of getting the document scores, you can also just retrieve the best documents with
```python
bm25.get_top_n(tokenized_query, corpus, n=1)
# ['It is quite windy in London']
```
And that's pretty much it!

--------------------------------

### Get document scores for a query

Source: https://github.com/dorianbrown/rank_bm25/blob/master/README.md

Tokenize the query and call get_scores to obtain relevance scores for each document. The output is an array of scores; here, the second document has a non-zero score.

```python
query = "windy London"
tokenized_query = query.split(" ")

doc_scores = bm25.get_scores(tokenized_query)
# array([0.        , 0.93729472, 0.        ])
```

--------------------------------

### rank_bm25 — Technical Reference > Entry point / core flow

Source: https://github.com/dorianbrown/rank_bm25/blob/master/_autodocs/README.md

1. Construct one of the three concrete classes with a tokenized corpus: `BM25Okapi(tokenized_corpus)`.
2. The base constructor (`BM25.__init__`) indexes the corpus, then dispatches to the subclass `_calc_idf` to build the `idf` map.
3. At query time, call `get_scores(query)` for a score per document, `get_batch_scores(query, doc_ids)` for a subset, or `get_top_n(query, documents, n=5)` for the best documents.
