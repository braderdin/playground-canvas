# python — difflib unified_diff SequenceMatcher get_close_matches patch

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### difflib.get_close_matches(word, possibilities, n=3, cutoff=0.6, *, autojunk=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/difflib.rst

Returns a list of the best approximate matches for a target sequence from a list of candidate possibilities. Results are sorted by similarity score with the closest match first.

```APIDOC
## difflib.get_close_matches

### Description
Return a list of the best "good enough" matches for `word` among candidate `possibilities`.

### Signature
`difflib.get_close_matches(word, possibilities, n=3, cutoff=0.6, *, autojunk=True)`

### Parameters
- **word** (sequence / str) - Required - Sequence for which close matches are desired.
- **possibilities** (list of sequences / list of str) - Required - List of sequences against which to match `word`.
- **n** (int) - Optional (default: `3`) - Maximum number of close matches to return; must be greater than 0.
- **cutoff** (float) - Optional (default: `0.6`) - Similarity score cutoff in the range [0, 1]. Possibilities scoring below this threshold are ignored.
- **autojunk** (bool) - Optional (default: `True`) - Keyword-only argument to enable or disable the automatic junk heuristic.

### Return Value
- **list** - A list of up to `n` matches sorted by similarity score, most similar first.

### Example
```python
from difflib import get_close_matches

matches = get_close_matches('appel', ['ape', 'apple', 'peach', 'puppy'])
# Output: ['apple', 'ape']
```
```

--------------------------------

### difflib.unified_diff(a, b, fromfile='', tofile='', fromfiledate='', tofiledate='', n=3, lineterm='\n', autojunk=True, color=False)

Source: https://github.com/python/cpython/blob/main/Doc/library/difflib.rst

Compares two lists of strings and generates a delta in unified diff format. Supports optional headers, context line control, junk heuristics, and colored output.

```APIDOC
## difflib.unified_diff(a, b, fromfile='', tofile='', fromfiledate='', tofiledate='', n=3, lineterm='\n', autojunk=True, color=False)

### Description
Compare `a` and `b` (lists of strings); return a delta (a generator generating the delta lines) in unified diff format.

### Parameters
- **a** (list of str) - Required. The original list of strings to compare.
- **b** (list of str) - Required. The modified list of strings to compare.
- **fromfile** (str, optional) - Default: `''`. Filename string for sequence `a` in the header.
- **tofile** (str, optional) - Default: `''`. Filename string for sequence `b` in the header.
- **fromfiledate** (str, optional) - Default: `''`. Modification time string for sequence `a`.
- **tofiledate** (str, optional) - Default: `''`. Modification time string for sequence `b`.
- **n** (int, optional) - Default: `3`. Number of context lines shown.
- **lineterm** (str, optional) - Default: `'\n'`. Line termination string used for diff control lines.
- **autojunk** (bool, optional) - Default: `True`. Keyword-only argument. If `False`, turns off the automatic junk heuristic.
- **color** (bool, optional) - Default: `False`. Set to `True` to enable colored output.

### Returns
A generator yielding delta lines in unified diff format.

### Example
```python
>>> s1 = ['bacon\n', 'eggs\n', 'ham\n', 'guido\n']
>>> s2 = ['python\n', 'eggy\n', 'hamster\n', 'guido\n']
>>> sys.stdout.writelines(unified_diff(s1, s2, fromfile='before.py', tofile='after.py'))
--- before.py
+++ after.py
@@ -1,4 +1,4 @@
-bacon
-eggs
-ham
+python
+eggy
+hamster
 guido
```
```

--------------------------------

### class difflib.SequenceMatcher(isjunk=None, a='', b='', autojunk=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/difflib.rst

Flexible class for comparing pairs of sequences of any type, provided the elements are hashable.

```APIDOC
### class difflib.SequenceMatcher(isjunk=None, a='', b='', autojunk=True)

Initialize a `SequenceMatcher` instance for comparing two sequences.

#### Parameters
- **isjunk** (*callable | None*, optional) - A one-argument function taking a sequence element and returning `True` if the element should be ignored as junk. Defaults to `None`.
- **a** (*sequence*, optional) - The first sequence to be compared. Elements must be hashable. Defaults to `''`.
- **b** (*sequence*, optional) - The second sequence to be compared. Elements must be hashable. Defaults to `''`.
- **autojunk** (*bool*, optional) - Flag to enable or disable automatic junk heuristics. Defaults to `True`.

#### Attributes
- **bjunk** (*set*) - Set of elements of *b* for which *isjunk* is `True`.
- **bpopular** (*set*) - Set of non-junk elements considered popular by the heuristic.
- **b2j** (*dict*) - Mapping of remaining elements of *b* to a list of positions where they occur.
```

--------------------------------

### difflib.get_close_matches(word, possibilities, n=3, cutoff=0.6, , autojunk=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/difflib.rst

Return a list of the best “good enough” matches.  *word* is a sequence for which
close matches are desired (typically a string), and *possibilities* is a list of
sequences against which to match *word* (typically a list of strings).

Optional argument *n* (default `3`) is the maximum number of close matches to
return; *n* must be greater than `0`.

Optional argument *cutoff* (default `0.6`) is a float in the range [0, 1].
Possibilities that don’t score at least that similar to *word* are ignored.

Setting the optional *autojunk* argument to `False` will turn
[automatic junk heuristic](#difflib-junk) off.

The best (no more than *n*) matches among the possibilities are returned in a
list, sorted by similarity score, most similar first.

Changed in version 3.16: Added keyword-only *autojunk* parameter.

--------------------------------

### Find similar sequences with get_close_matches()

Source: https://github.com/python/cpython/blob/main/Doc/library/difflib.rst

Returns a list of the best matches against a target word sorted by similarity score. Matches below the cutoff threshold (default 0.6) are omitted.

```python
>>> get_close_matches('appel', ['ape', 'apple', 'peach', 'puppy'])
['apple', 'ape']
>>> import keyword
>>> get_close_matches('wheel', keyword.kwlist)
['while']
>>> get_close_matches('pineapple', keyword.kwlist)
[]
>>> get_close_matches('accept', keyword.kwlist)
['except']
```
