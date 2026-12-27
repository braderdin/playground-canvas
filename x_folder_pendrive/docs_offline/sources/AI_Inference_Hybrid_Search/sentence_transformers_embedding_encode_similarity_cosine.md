# sentence-transformers — embedding encode similarity cosine

- Category: AI_Inference_Hybrid_Search
- Library ID: /huggingface/sentence-transformers
- Source: Context7 MCP

### Compute cosine similarities between sentence embeddings

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/sentence_transformer/usage/semantic_textual_similarity.rst

Uses SentenceTransformer to encode two lists of sentences and compute a similarity matrix with model.similarity. The example prints each pair with its cosine similarity score formatted to four decimals.

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Two lists of sentences
sentences1 = [
    "The new movie is awesome",
    "The cat sits outside",
    "A man is playing guitar",
]

sentences2 = [
    "The dog plays in the garden",
    "The new movie is so great",
    "A woman watches TV",
]

# Compute embeddings for both lists
embeddings1 = model.encode(sentences1)
embeddings2 = model.encode(sentences2)

# Compute cosine similarities
similarities = model.similarity(embeddings1, embeddings2)

# Output the pairs with their score
for idx_i, sentence1 in enumerate(sentences1):
    print(sentence1)
    for idx_j, sentence2 in enumerate(sentences2):
        print(f" - {sentence2: <30}: {similarities[idx_i][idx_j]:.4f}")
```

--------------------------------

### Use INSTRUCTOR model for information retrieval with cosine similarity

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/sentence_transformer/pretrained_models.md

Encodes a query and corpus with instructions for retrieval, then computes cosine similarity. The output is a tensor with similarity scores.

```python
from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

model = SentenceTransformer("hkunlp/instructor-large")
query = "where is the food stored in a yam plant"
query_instruction = (
    "Represent the Wikipedia question for retrieving supporting documents: "
)
corpus = [
    'Yams are perennial herbaceous vines native to Africa, Asia, and the Americas and cultivated for the consumption of their starchy tubers in many temperate and tropical regions. The tubers themselves, also called "yams", come in a variety of forms owing to numerous cultivars and related species.',
    "The disparate impact theory is especially controversial under the Fair Housing Act because the Act regulates many activities relating to housing, insurance, and mortgage loansâ€”and some scholars have argued that the theory's use under the Fair Housing Act, combined with extensions of the Community Reinvestment Act, contributed to rise of sub-prime lending and the crash of the U.S. housing market and ensuing global economic recession",
    "Disparate impact in United States labor law refers to practices in employment, housing, and other areas that adversely affect one group of people of a protected characteristic more than another, even though rules applied by employers or landlords are formally neutral. Although the protected classes vary by statute, most federal civil rights laws protect based on race, color, religion, national origin, and sex as protected traits, and some laws include disability status and other traits as well.",
]
corpus_instruction = "Represent the Wikipedia document for retrieval: "

query_embedding = model.encode(query, prompt=query_instruction)
corpus_embeddings = model.encode(corpus, prompt=corpus_instruction)
similarities = cos_sim(query_embedding, corpus_embeddings)
print(similarities)
# => tensor([[0.8835, 0.7037, 0.6970]])
```

--------------------------------

### cos_sim(a: list | np.ndarray | Tensor, b: list | np.ndarray | Tensor) -> Tensor

Source: https://github.com/huggingface/sentence-transformers/blob/main/docs/package_reference/util/similarity.rst

Computes the cosine similarity between two tensors.

```APIDOC
## cos_sim(a: list | np.ndarray | Tensor, b: list | np.ndarray | Tensor) -> Tensor

### Description
Computes the cosine similarity between two tensors.

### Signature
```python
def cos_sim(a: list | np.ndarray | Tensor, b: list | np.ndarray | Tensor) -> Tensor
```

### Parameters
- **a** (list | np.ndarray | Tensor) - First input.
- **b** (list | np.ndarray | Tensor) - Second input.

### Returns
- **Tensor** - Cosine similarity between the two tensors.
```

--------------------------------

### Compute similarities with model.similarity and change similarity function

Source: https://github.com/huggingface/sentence-transformers/blob/main/examples/sparse_encoder/applications/semantic_textual_similarity/README.rst

Shows how to compute similarities between embeddings using the default dot product and then switch to cosine similarity by setting model.similarity_fn_name to SimilarityFunction.COSINE. The output tensors illustrate the resulting similarity scores.

```python
similarities = model.similarity(embeddings, embeddings)
print(model.similarity_fn_name)
# => "dot"
print(similarities)
# tensor([[   35.629,     9.154,     0.098],
#         [    9.154,    27.478,     0.019],
#         [    0.098,     0.019,    29.553]])
```

```python
# Change the similarity function to Manhattan distance
model.similarity_fn_name = SimilarityFunction.COSINE
print(model.similarity_fn_name)
# => "cosine"

similarities = model.similarity(embeddings, embeddings)
print(similarities)
# tensor([[    1.000,     0.293,     0.003],
#         [    0.293,     1.000,     0.001],
#         [    0.003,     0.001,     1.000]])
```

--------------------------------

### Compute semantic textual similarity with SparseEncoder

Source: https://github.com/huggingface/sentence-transformers/blob/main/examples/sparse_encoder/applications/semantic_textual_similarity/README.rst

Computes sparse embeddings for two lists of sentences using the SPLADE model and prints cosine similarity scores for all pairs. The output shows a 3x3 matrix of scores; the highest score (24.0100) indicates the most semantically similar pair.

```python
from sentence_transformers import SparseEncoder

# Initialize the SPLADE model
model = SparseEncoder("naver/splade-cocondenser-ensembledistil")

# Two lists of sentences
sentences1 = [
    "The new movie is awesome",
    "The cat sits outside",
    "A man is playing guitar",
]

sentences2 = [
    "The dog plays in the garden",
    "The new movie is so great",
    "A woman watches TV",
]

# Compute embeddings for both lists
embeddings1 = model.encode(sentences1)
embeddings2 = model.encode(sentences2)

# Compute cosine similarities
similarities = model.similarity(embeddings1, embeddings2)

# Output the pairs with their score
for idx_i, sentence1 in enumerate(sentences1):
    print(sentence1)
    for idx_j, sentence2 in enumerate(sentences2):
        print(f" - {sentence2: <30}: {similarities[idx_i][idx_j]:.4f}")
```

```text
The new movie is awesome
- The dog plays in the garden   : 1.1750
- The new movie is so great     : 24.0100
- A woman watches TV            : 0.1358
The cat sits outside
- The dog plays in the garden   : 2.7264
- The new movie is so great     : 0.6256
- A woman watches TV            : 0.2129
A man is playing guitar
- The dog plays in the garden   : 7.5841
- The new movie is so great     : 0.0316
- A woman watches TV            : 1.5672
```
