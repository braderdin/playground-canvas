# pymongo — MongoClient collection find insert_one update_one aggregate index

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /mongodb/mongo-python-driver
- Source: Context7 MCP

### Basic PyMongo usage: connect, insert, query, index

Source: https://github.com/mongodb/mongo-python-driver/blob/main/README.md

Interactive Python session showing core PyMongo operations: connecting to a local MongoDB, inserting documents, querying, creating an index, and using sort/limit/skip. Outputs include ObjectId values and query results.

```pycon
>>> import pymongo
>>> client = pymongo.MongoClient("localhost", 27017)
>>> db = client.test
>>> db.name
'test'
>>> db.my_collection
Collection(Database(MongoClient('localhost', 27017), 'test'), 'my_collection')
>>> db.my_collection.insert_one({"x": 10}).inserted_id
ObjectId('4aba15ebe23f6b53b0000000')
>>> db.my_collection.insert_one({"x": 8}).inserted_id
ObjectId('4aba160ee23f6b543e000000')
>>> db.my_collection.insert_one({"x": 11}).inserted_id
ObjectId('4aba160ee23f6b543e000002')
>>> db.my_collection.find_one()
{'x': 10, '_id': ObjectId('4aba15ebe23f6b53b0000000')}
>>> for item in db.my_collection.find():
...     print(item["x"])
10
8
11
>>> db.my_collection.create_index("x")
'x_1'
>>> for item in db.my_collection.find().sort("x", pymongo.ASCENDING):
...     print(item["x"])
8
10
11
>>> [item["x"] for item in db.my_collection.find().limit(2).skip(1)]
[8, 11]
```

--------------------------------

### Replace Collection.insert with insert_one and insert_many

Source: https://github.com/mongodb/mongo-python-driver/blob/main/doc/migrate-to-pymongo4.rst

Shows the old insert() calls and the equivalent new insert_one() and insert_many() calls.

```python
collection.insert({'doc': 1})
collection.insert([{'doc': 2}, {'doc': 3}])
```

```python
collection.insert_one({'my': 'document'})
collection.insert_many([{'doc': 2}, {'doc': 3}])
```

--------------------------------

### Replace Collection.update with update_one and update_many

Source: https://github.com/mongodb/mongo-python-driver/blob/main/doc/migrate-to-pymongo4.rst

Shows the old update() calls and the equivalent update_one() and update_many() calls.

```python
collection.update({}, {'$set': {'a': 1}})
collection.update({}, {'$set': {'b': 1}}, multi=True)
```

```python
collection.update_one({}, {'$set': {'a': 1}})
collection.update_many({}, {'$set': {'b': 1}})
```

--------------------------------

### Synchronous Collection.find: projection, batch_size, max_time_ms, returns a Cursor

Source: https://github.com/mongodb/mongo-python-driver/blob/main/pymongo/synchronous/collection.py

The synchronous Collection.find() method. Its docstring documents the projection option (and the batch_size and max_time_ms find options) and states it returns an instance of pymongo.cursor.Cursor, which the implementation does by constructing Cursor(self, *args, **kwargs).

```python
    def find(self, *args: Any, **kwargs: Any) -> Cursor[_DocumentType]:
        """Query the database.

        The `filter` argument is a query document that all results
        must match. For example:

        >>> db.test.find({"hello": "world"})

        only matches documents that have a key "hello" with value
        "world".  Matches can have other keys *in addition* to
        "hello". The `projection` argument is used to specify a subset
        of fields that should be included in the result documents. By
        limiting results to a certain subset of fields you can cut
        down on network traffic and decoding time.

        Raises :class:`TypeError` if any of the arguments are of
        improper type. Returns an instance of
        :class:`~pymongo.cursor.Cursor` corresponding to this query.

        Cursors are closed automatically when they are exhausted (the last batch of data is
        retrieved from the database).
        If a cursor is not exhausted, it will be closed automatically upon garbage collection, which
        leaves resources open but unused for a potentially long period of time.
        To avoid this, best practice is to call :meth:`Cursor.close` when the cursor is no
        longer needed,
        or use the cursor in a with statement::

            with collection.find() as cursor:
                for doc in cursor:
                    print(doc)

        The :meth:`find` method obeys the :attr:`read_preference` of
        this :class:`Collection`.

        :param filter: A query document that selects which documents
            to include in the result set. Can be an empty document to include
            all documents.
        :param projection: a list of field names that should be
            returned in the result set or a dict specifying the fields
            to include or exclude. If `projection` is a list "_id" will
            always be returned. Use a dict to exclude fields from
            the result (e.g. projection={'_id': False}).
        # ...
        :param batch_size: Limits the number of documents returned in
            a single batch.
        # ...
        :param max_time_ms: Specifies a time limit for a query
            operation. If the specified time is exceeded, the operation will be
            aborted and :exc:`~pymongo.errors.ExecutionTimeout` is raised. Pass
            this as an alternative to calling
            :meth:`~pymongo.cursor.Cursor.max_time_ms` on the cursor.
        # ...
        """
        return Cursor(self, *args, **kwargs)
```

--------------------------------

### Collection > Collection.update is removed

Source: https://github.com/mongodb/mongo-python-driver/blob/main/doc/migrate-to-pymongo4.rst

### Collection.update is removed

Removed `pymongo.collection.Collection.update()`. Use
`update_one()`
to update a single document or
`update_many()` to update multiple
documents. Code like this:

```default
collection.update({}, {'$set': {'a': 1}})
collection.update({}, {'$set': {'b': 1}}, multi=True)
```

Can be changed to this:

```default
collection.update_one({}, {'$set': {'a': 1}})
collection.update_many({}, {'$set': {'b': 1}})
```
