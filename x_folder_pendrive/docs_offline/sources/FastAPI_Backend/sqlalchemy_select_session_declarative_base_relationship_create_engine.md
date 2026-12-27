# sqlalchemy — select Session declarative_base relationship create_engine

- Category: FastAPI_Backend
- Library ID: /sqlalchemy/sqlalchemy
- Source: Context7 MCP

### Performance > Writing your Own Suites

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/examples.rst

.. _examples_profiling_writeyourown:

Writing your Own Suites
-----------------------

The profiler suite system is extensible, and can be applied to your own set
of tests.  This is a valuable technique to use in deciding upon the proper
approach for some performance-critical set of routines.  For example,
if we wanted to profile the difference between several kinds of loading,
we can create a file ``test_loads.py``, with the following content::

    from examples.performance import Profiler
    from sqlalchemy import Integer, Column, create_engine, ForeignKey
    from sqlalchemy.orm import relationship, joinedload, subqueryload, Session
    from sqlalchemy.ext.declarative import declarative_base

    Base = declarative_base()
    engine = None
    session = None


    class Parent(Base):
        __tablename__ = "parent"
        id = Column(Integer, primary_key=True)
        children = relationship("Child")


    class Child(Base):
        __tablename__ = "child"
        id = Column(Integer, primary_key=True)
        parent_id = Column(Integer, ForeignKey("parent.id"))


    # Init with name of file, default number of items
    Profiler.init("test_loads", 1000)


    @Profiler.setup_once
    def setup_once(dburl, echo, num):
        "setup once.  create an engine, insert fixture data"
        global engine
        engine = create_engine(dburl, echo=echo)
        Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)
        sess = Session(engine)
        sess.add_all(
…

<a id="examples-spaceinvaders"></a>

--------------------------------

### SQLAlchemy 2.0 DeclarativeBase mapping with Mapped, mapped_column, ForeignKey and relationship (ORM Quickstart)

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/quickstart.rst

The canonical 2.0-type-annotated declarative mapping from the ORM quickstart, showing Base(DeclarativeBase), Mapped annotations, mapped_column, ForeignKey and relationship. This same walkthrough (with create_engine("sqlite://"), Session, select and Session.scalars) is the repo's main demonstration of the 2.0 ORM session/select flow the query asks about.

```python
    >>> from typing import List
    >>> from typing import Optional
    >>> from sqlalchemy import ForeignKey
    >>> from sqlalchemy import String
    >>> from sqlalchemy.orm import DeclarativeBase
    >>> from sqlalchemy.orm import Mapped
    >>> from sqlalchemy.orm import mapped_column
    >>> from sqlalchemy.orm import relationship

    >>> class Base(DeclarativeBase):
    ...     pass

    >>> class User(Base):
    ...     __tablename__ = "user_account"
    ...
    ...     id: Mapped[int] = mapped_column(primary_key=True)
    ...     name: Mapped[str] = mapped_column(String(30))
    ...     fullname: Mapped[Optional[str]]
    ...
    ...     addresses: Mapped[List["Address"]] = relationship(
    ...         back_populates="user", cascade="all, delete-orphan"
    ...     )
    ...
    ...     def __repr__(self) -> str:
    ...         return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"

    >>> class Address(Base):
    ...     __tablename__ = "address"
    ...
    ...     id: Mapped[int] = mapped_column(primary_key=True)
    ...     email_address: Mapped[str]
    ...     user_id: Mapped[int] = mapped_column(ForeignKey("user_account.id"))
    ...
    ...     user: Mapped["User"] = relationship(back_populates="addresses")
    ...
    ...     def __repr__(self) -> str:
    ...         return f"Address(id={self.id!r}, email_address={self.email_address!r})"
```

--------------------------------

### Class Mapping API > sqlalchemy.orm.declarative_base

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/mapping_api.rst

The :func:`_orm.declarative_base` function is a shorthand version
of using the :meth:`_orm.registry.generate_base`
method.  That is, the following::

    from sqlalchemy.orm import declarative_base

    Base = declarative_base()

Is equivalent to::

    from sqlalchemy.orm import registry

    mapper_registry = registry()
    Base = mapper_registry.generate_base()

See the docstring for :class:`_orm.registry`
and :meth:`_orm.registry.generate_base`
for more details.

--------------------------------

### Create declarative base using registry.generate_base

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/mapping_api.rst

Equivalent to declarative_base() using the registry object and its generate_base method.

```python
from sqlalchemy.orm import registry

mapper_registry = registry()
Base = mapper_registry.generate_base()
```

--------------------------------

### Simple SELECT with Session.scalars()

Source: https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/quickstart.rst

Use select() to create a Select object and Session.scalars() to iterate ORM objects. The example filters User rows with where() and in_().

```pycon+sql
>>> from sqlalchemy import select

>>> session = Session(engine)

>>> stmt = select(User).where(User.name.in_(["spongebob", "sandy"]))

>>> for user in session.scalars(stmt):
...     print(user)
{execsql}BEGIN (implicit)
SELECT user_account.id, user_account.name, user_account.fullname
FROM user_account
WHERE user_account.name IN (?, ?)
[...] ('spongebob', 'sandy'){stop}
User(id=1, name='spongebob', fullname='Spongebob Squarepants')
User(id=2, name='sandy', fullname='Sandy Cheeks')
```
