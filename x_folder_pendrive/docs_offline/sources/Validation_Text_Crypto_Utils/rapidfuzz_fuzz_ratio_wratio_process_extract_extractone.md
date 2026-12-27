# rapidfuzz — fuzz ratio WRatio process extract extractOne

- Category: Validation_Text_Crypto_Utils
- Library ID: /rapidfuzz/rapidfuzz
- Source: Context7 MCP

### extractOne

Source: https://github.com/rapidfuzz/rapidfuzz/blob/main/docs/reference/process.rst

Extracts the best matching choice from a list or mapping of choices for a given query string. Supports various scorers, scorer_kwargs, processor functions, and score_cutoff filtering.

```APIDOC
## extractOne

### Description
Extracts the best matching choice from a list or mapping of choices for a given query string. Supports various scorers, scorer_kwargs, processor functions, and score_cutoff filtering.

### Method
Function call

### Endpoint
`rapidfuzz.process.extractOne`

### Parameters
#### Function Parameters
- **query** (str) - Required - The string to match against choices.
- **choices** (list or dict) - Required - The list of strings or mapping of keys to strings to compare against.
- **scorer** (callable) - Optional - The scoring function to use (e.g., `rapidfuzz.fuzz.ratio`, `rapidfuzz.distance.Levenshtein.normalized_similarity`, `rapidfuzz.distance.Levenshtein.distance`).
- **scorer_kwargs** (dict) - Optional - Additional keyword arguments to pass to the scorer (e.g., `{"weights": (1,1,2)}`).
- **processor** (callable) - Optional - A function to preprocess the strings before comparison (e.g., `rapidfuzz.utils.default_process` or a lambda).
- **score_cutoff** (float or int) - Optional - A threshold to filter results. For normalized scorers, results below this cutoff are filtered out; for edit distance scorers, results above this cutoff are filtered out.

### Response
#### Success Response
Returns a tuple `(choice, score, index_or_key)` where `choice` is the matched string, `score` is the similarity or distance score, and `index_or_key` is the index in the list or the key from the mapping.

### Request Example
```pycon
>>> extractOne("abcd", ["abce"], scorer=ratio)
('abce', 75.0, 0)
>>> extractOne("abcd", ["abce"], scorer=Levenshtein.normalized_similarity)
('abce', 0.75, 0)
>>> extractOne("abcd", ["abce"], scorer=Levenshtein.distance)
('abce', 1, 0)
>>> extractOne("abcd", ["abce"], scorer=Levenshtein.distance, scorer_kwargs={"weights":(1,1,2)})
('abce', 2, 0)
>>> extractOne("abcd", {"key": "abce"}, scorer=ratio)
('abce', 75.0, 'key')
>>> extractOne("abcd", ["abcD"], scorer=ratio)
('abcD', 75.0, 0)
>>> extractOne("abcd", ["abcD"], scorer=ratio, processor=utils.default_process)
('abcD', 100.0, 0)
>>> extractOne("abcd", ["abcD"], scorer=ratio, processor=lambda s: s.upper())
('abcD', 100.0, 0)
>>> extractOne("abcd", ["abce"], scorer=ratio)
('abce', 75.0, 0)
>>> print(extractOne("abcd", ["abce"], scorer=ratio, score_cutoff=80))
None
>>> extractOne("abcd", ["abce"], scorer=Levenshtein.distance, scorer_kwargs={"weights":(1,1,2)})
('abce', 2, 0)
>>> print(extractOne("abcd", ["abce"], scorer=Levenshtein.distance, scorer_kwargs={"weights":(1,1,2)}, score_cutoff=1))
None
```

```

--------------------------------

### rapidfuzz.fuzz.WRatio

Source: https://github.com/rapidfuzz/rapidfuzz/blob/main/docs/reference/fuzz.rst

Calculates a weighted ratio based on the other ratio algorithms. It compares two strings and returns a similarity score between 0 and 100.

```APIDOC
## rapidfuzz.fuzz.WRatio

### Description
Calculates a weighted ratio based on the other ratio algorithms.

### Method
Function

### Endpoint
rapidfuzz.fuzz.WRatio(s1, s2, processor=None, score_cutoff=None)

### Parameters
- **s1** (str) - Required - First string to compare.
- **s2** (str) - Required - Second string to compare.
- **processor** (callable, optional) - Optional callable that is used to preprocess the strings before comparing them. Default is None, which deactivates this behaviour.
- **score_cutoff** (float, optional) - Optional argument for a score threshold as a float between 0 and 100. For ratio < score_cutoff 0 is returned instead. Default is 0, which deactivates this behaviour.

### Response
#### Success Response
- **similarity** (float) - Similarity between s1 and s2 as a float between 0 and 100.
```

--------------------------------

### rapidfuzz.fuzz.ratio(s1, s2, processor=None, score_cutoff=None)

Source: https://github.com/rapidfuzz/rapidfuzz/blob/main/docs/reference/fuzz.rst

Calculates the normalized Indel similarity between two strings. Returns a float between 0 and 100 representing the similarity score.

```APIDOC
## rapidfuzz.fuzz.ratio(s1, s2, processor=None, score_cutoff=None)

### Description
Calculates the normalized Indel similarity between two strings.

### Parameters
- **s1** (Sequence[Hashable]) - Required - First string to compare.
- **s2** (Sequence[Hashable]) - Required - Second string to compare.
- **processor** (callable, optional) - Optional - Optional callable that is used to preprocess the strings before comparing them. Default is None, which deactivates this behaviour.
- **score_cutoff** (float, optional) - Optional - Optional argument for a score threshold as a float between 0 and 100. For ratio < score_cutoff 0 is returned instead. Default is 0, which deactivates this behaviour.

### Returns
- **similarity** (float) - Similarity between s1 and s2 as a float between 0 and 100.

### Request Example
```pycon
>>> fuzz.ratio("this is a test", "this is a test!")
96.55172413793103
```
```

--------------------------------

### extract > rapidfuzz.process.extract > Parameters

Source: https://github.com/rapidfuzz/rapidfuzz/blob/main/docs/reference/process.rst

* **scorer** (*Callable* *,* *optional*) – Optional callable that is used to calculate the matching score between
    the query and each choice. This can be any of the scorers included in RapidFuzz
    (both scorers that calculate the edit distance or the normalized edit distance), or
    a custom function, which returns a normalized edit distance.
    fuzz.WRatio is used by default.

--------------------------------

### extract > rapidfuzz.process.extract

Source: https://github.com/rapidfuzz/rapidfuzz/blob/main/docs/reference/process.rst

Find the best matches in a list of choices. The list is sorted by the similarity.
When multiple choices have the same similarity, they are sorted by their index
