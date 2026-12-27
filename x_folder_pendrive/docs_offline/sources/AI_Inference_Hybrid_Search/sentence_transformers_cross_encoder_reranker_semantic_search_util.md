# sentence-transformers — cross encoder reranker semantic search util

- Category: AI_Inference_Hybrid_Search
- Library ID: /huggingface/sentence-transformers
- Source: Context7 MCP

### Define search function combining BM25, bi-encoder, and cross-encoder

Source: https://github.com/huggingface/sentence-transformers/blob/main/examples/sentence_transformer/applications/retrieve_rerank/retrieve_rerank_simple_wikipedia.ipynb

Defines a search function that takes a query, performs BM25 lexical search, bi-encoder semantic search, and cross-encoder re-ranking. Prints top-3 hits for each method. The function uses the previously defined bi_encoder, cross_encoder, corpus_embeddings, and bm25 objects.

```python
# This function will search all wikipedia articles for passages that
# answer the query
def search(query):
    print("Input question:", query)

    ##### BM25 search (lexical search) #####
    bm25_scores = bm25.get_scores(bm25_tokenizer(query))
    top_n = np.argpartition(bm25_scores, -5)[-5:]
    bm25_hits = [{"corpus_id": idx, "score": bm25_scores[idx]} for idx in top_n]
    bm25_hits = sorted(bm25_hits, key=lambda x: x["score"], reverse=True)

    print("Top-3 lexical search (BM25) hits")
    for hit in bm25_hits[0:3]:
        print("\t{:.3f}\t{}".format(hit["score"], passages[hit["corpus_id"]].replace("\n", " ")))

    ##### Semantic Search #####
    # Encode the query using the bi-encoder and find potentially relevant passages
    question_embedding = bi_encoder.encode(query, convert_to_tensor=True)
    question_embedding = question_embedding.cuda()
    hits = semantic_search(question_embedding, corpus_embeddings, top_k=top_k)
    hits = hits[0]  # Get the hits for the first query

    ##### Re-Ranking #####
    # Now, score all retrieved passages with the cross_encoder
    cross_inp = [[query, passages[hit["corpus_id"]]] for hit in hits]
    cross_scores = cross_encoder.predict(cross_inp)

    # Sort results by the cross-encoder scores
    for idx in range(len(cross_scores)):
        hits[idx]["cross-score"] = cross_scores[idx]

    # Output of top-5 hits from bi-encoder
    print("\n-------------------------\n")
    print("Top-3 Bi-Encoder Retrieval hits")
    hits = sorted(hits, key=lambda x: x["score"], reverse=True)
    for hit in hits[0:3]:
        print("\t{:.3f}\t{}".format(hit["score"], passages[hit["corpus_id"]].replace("\n", " ")))

    # Output of top-5 hits from re-ranker
    print("\n-------------------------\n")
    print("Top-3 Cross-Encoder Re-ranker hits")
    hits = sorted(hits, key=lambda x: x["cross-score"], reverse=True)
    for hit in hits[0:3]:
        print("\t{:.3f}\t{}".format(hit["cross-score"], passages[hit["corpus_id"]].replace("\n", " ")))
```

--------------------------------

### Retrieve & Re-Rank Demo over Simple Wikipedia

Source: https://github.com/huggingface/sentence-transformers/blob/main/examples/sparse_encoder/applications/retrieve_rerank/retrieve_rerank_simple_wikipedia.ipynb

This examples demonstrates the Retrieve & Re-Rank Setup and allows to search over [Simple Wikipedia](https://simple.wikipedia.org/wiki/Main_Page).

You can input a query or a question. The script then uses semantic search
to find relevant passages in Simple English Wikipedia (as it is smaller and fits better in RAM).

For semantic search, we use for dense encoder `SentenceTransformer('sentence-transformers/multi-qa-MiniLM-L6-cos-v1')` and for sparse one `ibm-granite/granite-embedding-30m-sparse` and retrieve 32 potentially passages that answer the input query.

Next, we use a more powerful CrossEncoder (`cross_encoder = CrossEncoder('cross-encoder/ms-marco-MiniLM-L6-v2')`) that
scores the query and all retrieved passages for their relevancy. The cross-encoder further boost the performance,
especially when you search over a corpus for which the bi-encoder was not trained for.

Note that for this examples the search is done manually to make it work in colab but if a proper index were used like the one in [this example](../semantic_search/semantic_search_seismic.py) the search would be instant.

--------------------------------

### Cross Encoder predict and rank for pairs

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/input_formats.rst

For Cross Encoder models, predict() scores pairs and rank() scores a query against a list of documents. Here, reranker is a Cross Encoder that supports text and images.

```python
scores = reranker.predict([("A cat", image_a), ("A dog", image_b)])
rankings = reranker.rank("A cat", [image_a, image_b])
```

--------------------------------

### Cross Encoder

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/quickstart.rst

Characteristics of Cross Encoder (a.k.a reranker) models:

1. Calculates a **similarity score** given **pairs of inputs** (typically text, but also images or other modalities).
2. Generally provides **superior performance** compared to a Sentence Transformer (a.k.a bi-encoder) model.
3. Often **slower** than a Sentence Transformer model, as it requires computation for each pair rather than each text.
4. Due to the previous 2 characteristics, Cross Encoders are often used to **re-rank the top-k results** from a Sentence Transformer model.

--------------------------------

### Single inputs, batches, and pairs

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/input_formats.rst

For Cross Encoder models, `predict()` scores pairs and `rank()` scores a query against a list of documents. Here, `reranker` is a Cross Encoder that supports text and images:

For CrossEncoder models with chat templates, the query message precedes the document message. Within each message, content follows the user’s dict key order and the order within each collection.
