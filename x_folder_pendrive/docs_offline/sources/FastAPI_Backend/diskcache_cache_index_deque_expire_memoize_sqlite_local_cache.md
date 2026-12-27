# diskcache — Cache Index Deque expire memoize sqlite local cache

- Category: FastAPI_Backend
- Library ID: /grantjenks/python-diskcache
- Source: Context7 MCP

### Deque

Source: https://github.com/grantjenks/python-diskcache/blob/master/docs/tutorial.rst

A collections.deque-compatible double-ended queue backed by a Cache. Provides fast access and editing at both ends, with persistent storage and cross-thread/process safety.

```APIDOC
## Deque

### Description
A double-ended queue (deque) backed by a Cache, compatible with collections.deque. Supports fast access and editing at both front and back, with persistent storage and no eviction or expiration.

### Constructor
`Deque(iterable=None, maxlen=None, directory=None)`

### Methods
- `pop()` - Remove and return an element from the right side.
- `popleft()` - Remove and return an element from the left side.
- `appendleft(item)` - Add an item to the left side.
- `append(item)` - Add an item to the right side.
- `__len__()` - Return the number of items in the deque.
- `__iter__()` - Iterate over items from left to right.

### Example
```pycon
>>> from diskcache import Deque
>>> deque = Deque(range(5, 10))
>>> deque.pop()
9
>>> deque.popleft()
5
>>> deque.appendleft('foo')
>>> len(deque)
4
>>> type(deque.directory).__name__
'str'
>>> other = Deque(directory=deque.directory)
>>> len(other)
4
>>> other.popleft()
'foo'
>>> thing = Deque('abcde', maxlen=3)
>>> list(thing)
['c', 'd', 'e']
```
```

--------------------------------

### Index

Source: https://github.com/grantjenks/python-diskcache/blob/master/docs/tutorial.rst

A mutable mapping and ordered dictionary backed by a Cache. Provides dictionary-like operations with persistent storage and no eviction or expiration.

```APIDOC
## Index

### Description
A mutable mapping and ordered dictionary backed by a Cache. Supports dictionary operations with persistent storage and no eviction or expiration.

### Constructor
`Index(iterable=None, directory=None)`

### Methods
- `__contains__(key)` - Check if a key exists.
- `__getitem__(key)` - Get the value for a key.
- `__delitem__(key)` - Delete a key.
- `__len__()` - Return the number of items.
- `popitem(last=True)` - Remove and return a (key, value) pair. If last is True, pop from the end; otherwise from the beginning.

### Example
```pycon
>>> from diskcache import Index
>>> index = Index([('a', 1), ('b', 2), ('c', 3)])
>>> 'b' in index
True
>>> index['c']
3
>>> del index['a']
>>> len(index)
2
>>> other = Index(index.directory)
>>> len(other)
2
>>> other.popitem(last=False)
('b', 2)
```
```

--------------------------------

### cache.expire()

Source: https://github.com/grantjenks/python-diskcache/blob/master/docs/tutorial.rst

Removes all expired items from the cache. Returns the number of items removed.

```APIDOC
## cache.expire()

### Description
Removes all expired items from the cache. Returns the number of items removed.

### Method
expire

### Endpoint
cache.expire()

### Parameters
None

### Request Example
```python
cache.expire()
```

### Response
Returns the number of items removed.

```

--------------------------------

### Index

Source: https://github.com/grantjenks/python-diskcache/blob/master/docs/tutorial.rst

`diskcache.Index` uses a `Cache` to provide a
[mutable mapping](https://docs.python.org/3/library/collections.abc.html#collections-abstract-base-classes)
and [ordered dictionary](https://docs.python.org/3/library/collections.html#collections.OrderedDict)
interface. `Index` objects inherit all the benefits of
`Cache` objects but never evict or expire items.

--------------------------------

### Deque

Source: https://github.com/grantjenks/python-diskcache/blob/master/docs/tutorial.rst

`diskcache.Deque` (pronounced “deck”) uses a `Cache` to provide a [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)-compatible
double-ended queue. Deques are a generalization of stacks and queues with fast
access and editing at both front and back sides. `Deque` objects use the `push`, `pull`, and `peek` methods of `Cache` objects but never evict or expire items.
