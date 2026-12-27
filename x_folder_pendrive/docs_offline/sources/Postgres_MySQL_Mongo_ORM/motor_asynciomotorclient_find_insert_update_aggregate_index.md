# motor — AsyncIOMotorClient find insert update aggregate index

- Category: Postgres_MySQL_Mongo_ORM
- Library ID: /mongodb/motor
- Source: Context7 MCP

### Querying Multiple Documents with find and to_list

Source: https://github.com/mongodb/motor/blob/master/doc/tutorial-asyncio.rst

Uses AsyncIOMotorCollection.find to create a cursor and then retrieves documents with to_list. The length argument is required to prevent buffering unlimited documents. The example finds documents with 'i' less than 5, sorted by 'i'.

```python
>>> async def do_find():
...     cursor = db.test_collection.find({"i": {"$lt": 5}}).sort("i")
...     for document in await cursor.to_list(length=100):
...         pprint.pprint(document)
...
>>> loop = client.get_io_loop()
>>> loop.run_until_complete(do_find())
{'_id': ObjectId('...'), 'i': 0}
{'_id': ObjectId('...'), 'i': 1}
{'_id': ObjectId('...'), 'i': 2}
{'_id': ObjectId('...'), 'i': 3}
{'_id': ObjectId('...'), 'i': 4}
```

--------------------------------

### Update multiple documents with update_many

Source: https://github.com/mongodb/motor/blob/master/doc/tutorial-asyncio.rst

Use AsyncIOMotorCollection.update_many to update all documents matching a query. The example sets 'key' to 'value' for all documents where 'i' is greater than 100.

```python
await coll.update_many({'i': {'$gt': 100}},
                       {'$set': {'key': 'value'}})
```

--------------------------------

### Inserting a Document with insert_one

Source: https://github.com/mongodb/motor/blob/master/doc/tutorial-asyncio.rst

Inserts a single document using AsyncIOMotorCollection.insert_one. The result's inserted_id is printed. The example runs with the event loop and shows output 'result ObjectId('...')'.

```python
>>> async def do_insert():
...     document = {"key": "value"}
...     result = await db.test_collection.insert_one(document)
...     print("result %s" % repr(result.inserted_id))
...
>>>
>>> import asyncio
>>> loop = client.get_io_loop()
>>> loop.run_until_complete(do_insert())
result ObjectId('...')
```

--------------------------------

### Update part of a document with update_one and $set

Source: https://github.com/mongodb/motor/blob/master/doc/tutorial-asyncio.rst

Use AsyncIOMotorCollection.update_one with MongoDB modifier operators like $set to update only part of a document. The example sets 'key' to 'value' on the document where 'i' is 51, leaving 'i' intact.

```python
>>> async def do_update():
...     coll = db.test_collection
...     result = await coll.update_one({"i": 51}, {"$set": {"key": "value"}})
...     print("updated %s document" % result.modified_count)
...     new_document = await coll.find_one({"i": 51})
...     print("document is now %s" % pprint.pformat(new_document))
...
>>> loop = client.get_io_loop()
>>> loop.run_until_complete(do_update())
updated 1 document
document is now {'_id': ObjectId('...'), 'i': 51, 'key': 'value'}
```

--------------------------------

### Querying for More Than One Document

Source: https://github.com/mongodb/motor/blob/master/doc/tutorial-asyncio.rst

Use :meth:`~motor.motor_asyncio.AsyncIOMotorCollection.find` to query for a set of documents.
:meth:`~motor.motor_asyncio.AsyncIOMotorCollection.find` does no I/O and does not require an ``await``
expression. It merely creates an :class:`~motor.motor_asyncio.AsyncIOMotorCursor` instance. The query is
actually executed on the server when you call :meth:`~motor.motor_asyncio.AsyncIOMotorCursor.to_list`
or execute an ``async for`` loop.

To find all documents with "i" less than 5:

.. doctest:: after-inserting-2000-docs

  >>> async def do_find():
  ...     cursor = db.test_collection.find({"i": {"$lt": 5}}).sort("i")
  ...     for document in await cursor.to_list(length=100):
  ...         pprint.pprint(document)
  ...
  >>> loop = client.get_io_loop()
  >>> loop.run_until_complete(do_find())
  {'_id': ObjectId('...'), 'i': 0}
  {'_id': ObjectId('...'), 'i': 1}
  {'_id': ObjectId('...'), 'i': 2}
  {'_id': ObjectId('...'), 'i': 3}
  {'_id': ObjectId('...'), 'i': 4}

A ``length`` argument is required when you call ``to_list`` to prevent Motor
from buffering an unlimited number of documents.
