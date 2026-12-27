# scikit-learn — tfidfvectorizer cosine_similarity pipeline

- Category: AI_Inference_Hybrid_Search
- Library ID: /scikit-learn/scikit-learn
- Source: Context7 MCP

### cosine_similarity()

Source: https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/metrics.rst

Computes the L2-normalized dot product of vectors, known as cosine similarity. This kernel is commonly used for computing similarity between documents represented as tf-idf vectors and accepts scipy.sparse matrices.

```APIDOC
## cosine_similarity()

### Description
Computes the L2-normalized dot product of vectors. If x and y are row vectors, their cosine similarity k is defined as k(x, y) = (x y^T) / (||x|| ||y||). This is called cosine similarity because Euclidean (L2) normalization projects the vectors onto the unit sphere, and their dot product is then the cosine of the angle between the points denoted by the vectors.

### Method
cosine_similarity()

### Parameters
- **x, y** - Input vectors (row vectors)

### Notes
- Accepts scipy.sparse matrices
- Popular choice for computing similarity of documents represented as tf-idf vectors
- When tf-idf vectors are normalized, cosine_similarity() is equivalent to linear_kernel(), only slower

### References
- C.D. Manning, P. Raghavan and H. Schütze (2008). Introduction to Information Retrieval. Cambridge University Press.
```

--------------------------------

### Cosine similarity

Source: https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/metrics.rst

`cosine_similarity()` computes the L2-normalized dot product of vectors.
That is, if $x$ and $y$ are row vectors,
their cosine similarity $k$ is defined as:

$$
k(x, y) = \frac{x y^\top}{\|x\| \|y\|}
$$

This is called cosine similarity, because Euclidean (L2) normalization
projects the vectors onto the unit sphere,
and their dot product is then the cosine of the angle between the points
denoted by the vectors.

This kernel is a popular choice for computing the similarity of documents
represented as tf-idf vectors.
`cosine_similarity()` accepts `scipy.sparse` matrices.
(Note that the tf-idf functionality in `sklearn.feature_extraction.text`
can produce normalized vectors, in which case `cosine_similarity()`
is equivalent to `linear_kernel()`, only slower.)

--------------------------------

### Fit TfidfVectorizer on Corpus

Source: https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/feature_extraction.rst

TfidfVectorizer combines CountVectorizer and TfidfTransformer. This example fits it to a corpus and returns a sparse matrix.

```python
>>> from sklearn.feature_extraction.text import TfidfVectorizer
>>> vectorizer = TfidfVectorizer()
>>> vectorizer.fit_transform(corpus)
<Compressed Sparse...dtype 'float64'
  with 19 stored elements and shape (4, 9)>
```

--------------------------------

### Pipelines and composite estimators > Pipeline: chaining estimators

Source: https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/compose.rst

Calling `fit` on the pipeline is the same as calling `fit` on
each estimator in turn, `transform` the input and pass it on to the next step.
The pipeline has all the methods that the last estimator in the pipeline has,
i.e. if the last estimator is a classifier, the `Pipeline` can be used
as a classifier. If the last estimator is a transformer, again, so is the
pipeline.

--------------------------------

### sklearn.metrics.pairwise.cosine_similarity()

Source: https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/array_api.rst

Computes the cosine similarity between samples in X and Y. This function is part of the Array API support in scikit-learn.

```APIDOC
## sklearn.metrics.pairwise.cosine_similarity()

### Description
Computes the cosine similarity between samples in X and Y. This function is part of the Array API support in scikit-learn.

### Method
Function

### Endpoint
sklearn.metrics.pairwise.cosine_similarity()

### Parameters
No parameters are documented in the source.

### Response
No response schema is documented in the source.
```
