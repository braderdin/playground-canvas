# sqlalchemy — AsyncSession create_async_engine async_sessionmaker asyncio

- Category: FastAPI_Backend
- Library ID: /sqlalchemy/sqlalchemy
- Source: Context7 MCP

### async_sessionmaker usage example

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/extensions/asyncio.rst

Example of using async_sessionmaker to create a reusable factory for AsyncSession instances. Shows creating an engine, factory, and running SQL.

```python
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker


async def run_some_sql(
    async_session: async_sessionmaker[AsyncSession],
) -> None:
    async with async_session() as session:
        session.add(SomeObject(data="object"))
        session.add(SomeOtherObject(name="other object"))
        await session.commit()


async def main() -> None:
    # an AsyncEngine, which the AsyncSession will use for connection
    # resources
    engine = create_async_engine(
        "postgresql+asyncpg://scott:tiger@localhost/"
    )

    # create a reusable factory for new AsyncSession instances
    async_session = async_sessionmaker(engine)

    await run_some_sql(async_session)

    await engine.dispose()
```

--------------------------------

### Async SQLAlchemy ORM Example with AsyncAttrs and async_sessionmaker

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/extensions/asyncio.rst

Complete example demonstrating async ORM operations with SQLAlchemy, including model definition, session management, and querying. Uses AsyncAttrs for awaitable attribute access and async_sessionmaker with expire_on_commit=False.

```python
from __future__ import annotations

import asyncio
import datetime
from typing import List

from sqlalchemy import ForeignKey
from sqlalchemy import func
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy.orm import selectinload


class Base(AsyncAttrs, DeclarativeBase):
    pass

class B(Base):
    __tablename__ = "b"

    id: Mapped[int] = mapped_column(primary_key=True)
    a_id: Mapped[int] = mapped_column(ForeignKey("a.id"))
    data: Mapped[str]

class A(Base):
    __tablename__ = "a"

    id: Mapped[int] = mapped_column(primary_key=True)
    data: Mapped[str]
    create_date: Mapped[datetime.datetime] = mapped_column(server_default=func.now())
    bs: Mapped[List[B]] = relationship()

async def insert_objects(async_session: async_sessionmaker[AsyncSession]) -> None:
    async with async_session() as session:
        async with session.begin():
            session.add_all(
                [
                    A(bs=[B(data="b1"), B(data="b2")], data="a1"),
                    A(bs=[], data="a2"),
                    A(bs=[B(data="b3"), B(data="b4")], data="a3"),
                ]
            )


async def select_and_update_objects(
    async_session: async_sessionmaker[AsyncSession],
) -> None:
    async with async_session() as session:
        stmt = select(A).order_by(A.id).options(selectinload(A.bs))

        result = await session.execute(stmt)

        for a in result.scalars():
            print(a, a.data)
            print(f"created at: {a.create_date}")
            for b in a.bs:
                print(b, b.data)

        result = await session.execute(select(A).order_by(A.id).limit(1))

        a1 = result.scalars().one()

        a1.data = "new data"

        await session.commit()

        # access attribute subsequent to commit; this is what
        # expire_on_commit=False allows
        print(a1.data)

        # alternatively, AsyncAttrs may be used to access any attribute
        # as an awaitable (new in 2.0.13)
        for b1 in await a1.awaitable_attrs.bs:
            print(b1, b1.data)


async def async_main() -> None:
    engine = create_async_engine("sqlite+aiosqlite://", echo=True)

    # async_sessionmaker: a factory for new AsyncSession objects.
    # expire_on_commit - don't expire objects after transaction commit
    async_session = async_sessionmaker(engine, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await insert_objects(async_session)
    await select_and_update_objects(async_session)

    # for AsyncEngine created in function scope, close and
    # clean-up pooled connections
    await engine.dispose()


asyncio.run(async_main())
```

```sql
BEGIN (implicit)
...
CREATE TABLE a (
    id INTEGER NOT NULL,
    data VARCHAR NOT NULL,
    create_date DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    PRIMARY KEY (id)
)
...
CREATE TABLE b (
    id INTEGER NOT NULL,
    a_id INTEGER NOT NULL,
    data VARCHAR NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY(a_id) REFERENCES a (id)
)
...
COMMIT
BEGIN (implicit)
INSERT INTO a (data) VALUES (?) RETURNING id, create_date
[...] ('a1',)
...
INSERT INTO b (a_id, data) VALUES (?, ?) RETURNING id
[...] (1, 'b2')
...
COMMIT
BEGIN (implicit)
SELECT a.id, a.data, a.create_date
FROM a ORDER BY a.id
[...] ()
SELECT b.a_id, b.id, b.data
FROM b
WHERE b.a_id IN (?, ?, ?)
[...] (1, 2, 3)
<A object at ...> a1
created at: ...
<B object at ...> b1
<B object at ...> b2
<A object at ...> a2
created at: ...
<A object at ...> a3
created at: ...
<B object at ...> b3
<B object at ...> b4
SELECT a.id, a.data, a.create_date
FROM a ORDER BY a.id
LIMIT ? OFFSET ?
[...] (1, 0)
UPDATE a SET data=? WHERE a.id = ?
[...] ('new data', 1)
COMMIT
new data
<B object at ...> b1
<B object at ...> b2
```

--------------------------------

### sqlalchemy.ext.asyncio.async_sessionmaker

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/extensions/asyncio.rst

A configurable :class:`.AsyncSession` factory.

The :class:`.async_sessionmaker` factory works in the same way as the
:class:`.sessionmaker` factory, to generate new :class:`.AsyncSession`
objects when called, creating them given
the configurational arguments established here.

e.g.::

    from sqlalchemy.ext.asyncio import create_async_engine
    from sqlalchemy.ext.asyncio import AsyncSession
    from sqlalchemy.ext.asyncio import async_sessionmaker


    async def run_some_sql(
        async_session: async_sessionmaker[AsyncSession],
    ) -> None:
        async with async_session() as session:
            session.add(SomeObject(data="object"))
            session.add(SomeOtherObject(name="other object"))
            await session.commit()


    async def main() -> None:
        # an AsyncEngine, which the AsyncSession will use for connection
        # resources
        engine = create_async_engine(
            "postgresql+asyncpg://scott:tiger@localhost/"
        )

        # create a reusable factory for new AsyncSession instances
        async_session = async_sessionmaker(engine)

        await run_some_sql(async_session)

        await engine.dispose()

The :class:`.async_sessionmaker` is useful so that different parts
of a program can create new :class:`.AsyncSession` objects with a
fixed configuration established up front.  Note that :class:`.AsyncSession`
objects may also be instantiated directly when not using
:class:`.async_sessionmaker`.

.. versionadded:: 2.0  :class:`.async_sessionmaker` provides a
   :class:`.sessionmaker` class that's dedicated to the
   :class:`.AsyncSession` object, including pep-484 typing support.

.. seealso::

    :ref:`asyncio_orm` - shows example use

    :class:`.sessionmaker`  - general overview of the
     :class:`.sessionmaker` architecture


    :ref:`session_getting` - introductory text on creating
    sessions using :class:`.sessionmaker`.

--------------------------------

### sqlalchemy.ext.asyncio.create_async_engine

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/extensions/asyncio.rst

Create a new async engine instance. Arguments passed to create_async_engine are mostly identical to those passed to the create_engine function. The specified dialect must be an asyncio-compatible dialect such as asyncpg.

```APIDOC
## create_async_engine

### Description
Create a new async engine instance. Arguments passed to create_async_engine are mostly identical to those passed to the create_engine function. The specified dialect must be an asyncio-compatible dialect such as asyncpg.

### Method
create_async_engine

### Parameters
- **url** (Union[str, URL]) - Required - The database URL.
- **kw** (Any) - Optional - Additional keyword arguments.
  - **async_creator** - Optional - An async callable which returns a driver-level asyncio connection. If given, the function should take no arguments, and return a new asyncio connection from the underlying asyncio database driver; the connection will be wrapped in the appropriate structures to be used with the AsyncEngine. Note that the parameters specified in the URL are not applied here, and the creator function should use its own connection parameters. This parameter is the asyncio equivalent of the creator parameter of the create_engine function. Added in version 2.0.16.

### Returns
AsyncEngine - A new async engine instance.
```

--------------------------------

### Engine API Documentation > sqlalchemy.ext.asyncio.create_async_engine

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/extensions/asyncio.rst

Create a new async engine instance.

Arguments passed to :func:`_asyncio.create_async_engine` are mostly
identical to those passed to the :func:`_sa.create_engine` function.
The specified dialect must be an asyncio-compatible dialect
such as :ref:`dialect-postgresql-asyncpg`.

.. versionadded:: 1.4

:param async_creator: an async callable which returns a driver-level
    asyncio connection. If given, the function should take no arguments,
    and return a new asyncio connection from the underlying asyncio
    database driver; the connection will be wrapped in the appropriate
    structures to be used with the :class:`.AsyncEngine`.   Note that the
    parameters specified in the URL are not applied here, and the creator
    function should use its own connection parameters.

    This parameter is the asyncio equivalent of the
    :paramref:`_sa.create_engine.creator` parameter of the
    :func:`_sa.create_engine` function.

    .. versionadded:: 2.0.16
