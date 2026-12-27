# python — data structures list dict deque heap bisect sorting key

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### list.sort(*, key=None, reverse=False)

Source: https://github.com/python/cpython/blob/main/Doc/builtins/stdtypes.rst

Sorts the list in place using only < comparisons between items. The sort is stable and modifies the list directly, returning None. Two keyword-only arguments are accepted: key and reverse.

```APIDOC
## list.sort(*, key=None, reverse=False)

### Description
Sorts the list in place using only < comparisons between items. The sort is stable and modifies the list directly, returning None. Two keyword-only arguments are accepted: key and reverse.

### Method
Method

### Endpoint
list.sort(*, key=None, reverse=False)

### Parameters
- **key** (function) - Optional - A function of one argument that extracts a comparison key from each list element (e.g., key=str.lower). The default None sorts items directly without a separate key.
- **reverse** (bool) - Optional - If True, the list elements are sorted as if each comparison were reversed. Default is False.

### Response
Returns None. The list is sorted in place.

### Example
```python
# Sort a list of numbers
numbers = [3, 1, 4, 1, 5]
numbers.sort()
# numbers becomes [1, 1, 3, 4, 5]

# Sort with a key function
words = ['banana', 'apple', 'cherry']
words.sort(key=len)
# words becomes ['apple', 'banana', 'cherry']

# Sort in reverse order
numbers.sort(reverse=True)
# numbers becomes [5, 4, 3, 1, 1]
```
```

--------------------------------

### *class* list(iterable=(),) > sort(, key=None, reverse=False)

Source: https://github.com/python/cpython/blob/main/Doc/builtins/stdtypes.rst

This method sorts the list in place, using only `<` comparisons
between items. Exceptions are not suppressed - if any comparison operations
fail, the entire sort operation will fail (and the list will likely be left
in a partially modified state).

[`sort()`](#list.sort) accepts two arguments that can only be passed by keyword
([keyword-only arguments](../glossary.md#keyword-only-parameter)):

*key* specifies a function of one argument that is used to extract a
comparison key from each list element (for example, `key=str.lower`).
The key corresponding to each item in the list is calculated once and
then used for the entire sorting process. The default value of `None`
means that list items are sorted directly without calculating a separate
key value.

The [`functools.cmp_to_key()`](../library/functools.md#functools.cmp_to_key) utility is available to convert a 2.x
style *cmp* function to a *key* function.

*reverse* is a boolean value.  If set to `True`, then the list elements
are sorted as if each comparison were reversed.

This method modifies the sequence in place for economy of space when
sorting a large sequence.  To remind users that it operates by side
effect, it does not return the sorted sequence (use [`sorted()`](functions.md#sorted) to
explicitly request a new sorted list instance).

The [`sort()`](#list.sort) method is guaranteed to be stable.  A sort is stable if it
guarantees not to change the relative order of elements that compare equal
— this is helpful for sorting in multiple passes (for example, sort by
department, then by salary grade).

For sorting examples and a brief sorting tutorial, see [Sorting techniques](../howto/sorting.md#sortinghowto).

**CPython implementation detail:** While a list is being sorted, the effect of attempting to mutate, or even
inspect, the list is undefined.  The C implementation of Python makes the
list appear empty for the duration, and raises [`ValueError`](exceptions.md#ValueError) if it can
detect that the list has been mutated during a sort.

--------------------------------

### bisect.bisect_left(a, x, lo=0, hi=len(a), *, key=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/bisect.rst

Locates the insertion point for x in a to maintain sorted order. If x is already present in a, returns the insertion point before (to the left of) any existing entries.

```APIDOC
### bisect.bisect_left(a, x, lo=0, hi=len(a), *, key=None)

Locate the insertion point for `x` in `a` to maintain sorted order.

#### Parameters
- **a** (sequence) - The sorted sequence to search.
- **x** - The value to locate an insertion point for.
- **lo** (int, optional) - Lower bound index of the slice to consider. Default is `0`.
- **hi** (int, optional) - Upper bound index of the slice to consider. Default is `len(a)`.
- **key** (callable, optional) - A key function of one argument used to extract a comparison key from each element in the array. Default is `None`.

#### Returns
- **int** - The insertion index `ip` such that `all(elem < x for elem in a[lo : ip])` is true for the left slice and `all(elem >= x for elem in a[ip : hi])` is true for the right slice.
```

--------------------------------

### heapq — Heap queue algorithm

Source: https://github.com/python/cpython/blob/main/Doc/library/heapq.rst

This module provides an implementation of the heap queue algorithm, also known
as the priority queue algorithm.

Min-heaps are binary trees for which every parent node has a value less than
or equal to any of its children.
We refer to this condition as the heap invariant.

For min-heaps, this implementation uses lists for which
`heap[k] <= heap[2*k+1]` and `heap[k] <= heap[2*k+2]` for all *k* for which
the compared elements exist.  Elements are counted from zero.  The interesting
property of a min-heap is that its smallest element is always the root,
`heap[0]`.

Max-heaps satisfy the reverse invariant: every parent node has a value
*greater* than any of its children.  These are implemented as lists for which
`maxheap[2*k+1] <= maxheap[k]` and `maxheap[2*k+2] <= maxheap[k]` for all
*k* for which the compared elements exist.
The root, `maxheap[0]`, contains the *largest* element;
`heap.sort(reverse=True)` maintains the max-heap invariant.

The `heapq` API differs from textbook heap algorithms in two aspects: (a)
We use zero-based indexing.  This makes the relationship between the index for
a node and the indexes for its children slightly less obvious, but is more
suitable since Python uses zero-based indexing. (b) Textbooks often focus on
max-heaps, due to their suitability for in-place sorting. Our implementation
favors min-heaps as they better correspond to Python [`lists`](../builtins/stdtypes.md#list).

These two aspects make it possible to view the heap as a regular Python list
without surprises: `heap[0]` is the smallest item, and `heap.sort()`
maintains the heap invariant!

Like [`list.sort()`](../builtins/stdtypes.md#list.sort), this implementation uses only the `<` operator
for comparisons, for both min-heaps and max-heaps.

In the API below, and in this documentation, the unqualified term *heap*
generally refers to a min-heap.
The API for max-heaps is named using a `_max`  suffix.

To create a heap, use a list initialized as `[]`, or transform an existing list
into a min-heap or max-heap using the [`heapify()`](#heapq.heapify) or [`heapify_max()`](#heapq.heapify_max)
functions, respectively.

The following functions are provided for min-heaps:

--------------------------------

### `bisect` — Array bisection algorithm > bisect.bisect_left(a, x, lo=0, hi=len(a), , key=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/bisect.rst

Locate the insertion point for *x* in *a* to maintain sorted order.
The parameters *lo* and *hi* may be used to specify a subset of the list
which should be considered; by default the entire list is used.  If *x* is
already present in *a*, the insertion point will be before (to the left of)
any existing entries.  The return value is suitable for use as the first
parameter to `list.insert()` assuming that *a* is already sorted.

The returned insertion point *ip* partitions the array *a* into two
slices such that `all(elem < x for elem in a[lo : ip])` is true for the
left slice and `all(elem >= x for elem in a[ip : hi])` is true for the
right slice.

*key* specifies a [key function](../glossary.md#term-key-function) of one argument that is used to
extract a comparison key from each element in the array.  To support
searching complex records, the key function is not applied to the *x* value.

If *key* is `None`, the elements are compared directly and
no key function is called.

Changed in version 3.10: Added the *key* parameter.
