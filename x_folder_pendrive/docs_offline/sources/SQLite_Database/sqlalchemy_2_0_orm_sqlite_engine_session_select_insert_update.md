# sqlalchemy — 2.0 orm sqlite engine session select insert update

- Category: SQLite_Database
- Library ID: /sqlalchemy/sqlalchemy
- Source: Context7 MCP

### Bulk insert using insert() with Session.execute

Source: https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_0_55/doc/build/orm/queryguide/dml.rst

Pass an insert() construct and a list of parameter dictionaries to Session.execute to perform a bulk ORM insert. Keys must match ORM mapped attribute names, not database column names.

```python
>>> from sqlalchemy import insert
>>> session.execute(
...     insert(User),
...     [
...         {"name": "spongebob", "fullname": "Spongebob Squarepants"},
...         {"name": "sandy", "fullname": "Sandy Cheeks"},
...         {"name": "patrick", "fullname": "Patrick Star"},
...         {"name": "squidward", "fullname": "Squidward Tentacles"},
...         {"name": "ehkrabs", "fullname": "Eugene H. Krabs"},
...     ],
... )
```

```sql
INSERT INTO user_account (name, fullname) VALUES (?, ?)
[...] [('spongebob', 'Spongebob Squarepants'), ('sandy', 'Sandy Cheeks'), ('patrick', 'Patrick Star'),
('squidward', 'Squidward Tentacles'), ('ehkrabs', 'Eugene H. Krabs')]
```

--------------------------------

### Execute a Select with Session.execute and iterate scalars()

Source: https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_0_55/doc/build/orm/queryguide/select.rst

Pass the Select to Session.execute to get a Result, then use scalars() to iterate ORM objects.

```python
>>> result = session.execute(stmt)
{execsql}SELECT user_account.id, user_account.name, user_account.fullname
FROM user_account
WHERE user_account.name = ?
[...] ('spongebob',){stop}
>>> for user_obj in result.scalars():
...     print(f"{user_obj.name} {user_obj.fullname}")
spongebob Spongebob Squarepants
```

--------------------------------

### SQLite upsert with ON CONFLICT DO UPDATE using sqlite_upsert

Source: https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_0_55/doc/build/orm/queryguide/dml.rst

Use the SQLite dialect's insert() to build an Insert with on_conflict_do_update, then execute via Session.execute. The values() dictionaries are interpreted as ORM mapped attribute keys, not column names.

```python
>>> from sqlalchemy.dialects.sqlite import insert as sqlite_upsert
>>> stmt = sqlite_upsert(User).values(
...     [
...         {"name": "spongebob", "fullname": "Spongebob Squarepants"},
...         {"name": "sandy", "fullname": "Sandy Cheeks"},
...         {"name": "patrick", "fullname": "Patrick Star"},
...         {"name": "squidward", "fullname": "Squidward Tentacles"},
...         {"name": "ehkrabs", "fullname": "Eugene H. Krabs"},
...     ]
... )
>>> stmt = stmt.on_conflict_do_update(
...     index_elements=[User.name], set_=dict(fullname=stmt.excluded.fullname)
... )
>>> session.execute(stmt)
{execsql}INSERT INTO user_account (name, fullname)
VALUES (?, ?), (?, ?), (?, ?), (?, ?), (?, ?)
ON CONFLICT (name) DO UPDATE SET fullname = excluded.fullname
[...] ('spongebob', 'Spongebob Squarepants', 'sandy', 'Sandy Cheeks',
'patrick', 'Patrick Star', 'squidward', 'Squidward Tentacles',
'ehkrabs', 'Eugene H. Krabs')
{stop}<...>
```

--------------------------------

### Perform a bulk update using 2.0 style update statement

Source: https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_0_55/doc/build/changelog/migration_14.rst

Executes a bulk update using the 2.0-style update construct passed to Session.execute(). Passes ORM synchronization settings through the execution_options method.

```python
with Session(engine, future=True) as sess:
    stmt = (
        update(User)
        .where(User.name == "sandy")
        .values(password="foobar")
        .execution_options(synchronize_session="fetch")
    )

    sess.execute(stmt)
```

--------------------------------

### ORM UPDATE with WHERE ... RETURNING and synchronize_session='fetch'

Source: https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_0_55/doc/build/changelog/whatsnew_20.rst

Use update(User) with .where(), .values(), and .returning(User) to update rows and return ORM objects. Pass execution_options={"synchronize_session": "fetch"} to session.scalars to synchronize the session.

```python
>>> from sqlalchemy import update
>>> stmt = (
...     update(User)
...     .where(User.name == "squidward")
...     .values(name="spongebob")
...     .returning(User)
... )
>>> result = session.scalars(stmt, execution_options={"synchronize_session": "fetch"})
>>> print(result.all())
```
