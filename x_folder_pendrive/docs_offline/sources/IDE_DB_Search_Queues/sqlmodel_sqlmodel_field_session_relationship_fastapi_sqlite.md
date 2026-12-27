# sqlmodel — SQLModel Field Session Relationship fastapi sqlite

- Category: IDE_DB_Search_Queues
- Library ID: /fastapi/sqlmodel
- Source: Context7 MCP

### Define Relationship Attributes > Declare Relationship Attributes

Source: https://github.com/fastapi/sqlmodel/blob/main/docs/tutorial/relationship-attributes/define-relationships-attributes.md

Up to now, we have only used the `team_id` column to connect the tables when querying with `select()`:

```python
from sqlmodel import Field, Session, SQLModel, create_engine


class Team(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    headquarters: str


class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    secret_name: str
    age: int | None = Field(default=None, index=True)

    team_id: int | None = Field(default=None, foreign_key="team.id")
```

This is a **plain field** like all the others, all representing a **column in the table**.

But now let's add a couple of new special attributes to these model classes, let's add `Relationship` attributes.

First, import `Relationship` from `sqlmodel`:

```python
from sqlmodel import Field, Relationship, Session, SQLModel, create_engine
```

Next, use that `Relationship` to declare a new attribute in the model classes:

```python
from sqlmodel import Field, Relationship, Session, SQLModel, create_engine


class Team(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    headquarters: str

    heroes: list["Hero"] = Relationship(back_populates="team")


class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    secret_name: str
    age: int | None = Field(default=None, index=True)

    team_id: int | None = Field(default=None, foreign_key="team.id")
    team: Team | None = Relationship(back_populates="heroes")
```

--------------------------------

### SQLModel code for models and engine

Source: https://github.com/fastapi/sqlmodel/blob/main/docs/tutorial/fastapi/simple-hero-api.md

Defines the Hero table model and creates the SQLite engine with check_same_thread disabled for FastAPI's multi-threaded request handling. Includes a function to create tables.

```python
from sqlmodel import Field, Session, SQLModel, create_engine, select
class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    secret_name: str
    age: int | None = Field(default=None, index=True)


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, echo=True, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

```

--------------------------------

### SQLModel table models with relationship attributes

Source: https://github.com/fastapi/sqlmodel/blob/main/docs/tutorial/fastapi/teams.md

Defines Team and Hero table models with Relationship() attributes for automatic data fetching. Relationship attributes are only in table models, not in base or public models. Includes TeamCreate, TeamPublic, TeamUpdate, HeroBase, HeroPublic, HeroCreate, and HeroUpdate models.

```python
class TeamBase(SQLModel):
    name: str = Field(index=True)
    headquarters: str


class Team(TeamBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

    heroes: list["Hero"] = Relationship(back_populates="team")


class TeamCreate(TeamBase):
    pass


class TeamPublic(TeamBase):
    id: int


class TeamUpdate(SQLModel):
    name: str | None = None
    headquarters: str | None = None


class HeroBase(SQLModel):
    name: str = Field(index=True)
    secret_name: str
    age: int | None = Field(default=None, index=True)

    team_id: int | None = Field(default=None, foreign_key="team.id")


class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

    team: Team | None = Relationship(back_populates="heroes")


class HeroPublic(HeroBase):
    id: int


class HeroCreate(HeroBase):
    pass


class HeroUpdate(SQLModel):
    name: str | None = None
    secret_name: str | None = None
    age: int | None = None
    team_id: int | None = None
```

--------------------------------

### Full FastAPI app with session dependency for CRUD operations

Source: https://github.com/fastapi/sqlmodel/blob/main/docs/tutorial/fastapi/session-with-dependency.md

Complete example of path operations using the session dependency. Includes imports, get_session generator, and CRUD endpoints for heroes. The with block is removed and replaced by the dependency injection.

```Python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select
def get_session():
    with Session(engine) as session:
        yield session
@app.post("/heroes/", response_model=HeroPublic)
def create_hero(session: Annotated[Session, Depends(get_session)], hero: HeroCreate):
    db_hero = Hero.model_validate(hero)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero


@app.get("/heroes/", response_model=list[HeroPublic])
def read_heroes(
    session: Annotated[Session, Depends(get_session)],
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return heroes


@app.get("/heroes/{hero_id}", response_model=HeroPublic)
def read_hero(session: Annotated[Session, Depends(get_session)], hero_id: int):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


@app.patch("/heroes/{hero_id}", response_model=HeroPublic)
def update_hero(
    session: Annotated[Session, Depends(get_session)], hero_id: int, hero: HeroUpdate
):
    db_hero = session.get(Hero, hero_id)
    if not db_hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    hero_data = hero.model_dump(exclude_unset=True)
    db_hero.sqlmodel_update(hero_data)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero


@app.delete("/heroes/{hero_id}")
def delete_hero(session: Annotated[Session, Depends(get_session)], hero_id: int):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}
```

--------------------------------

### Declare session dependency in path operation parameters

Source: https://github.com/fastapi/sqlmodel/blob/main/docs/tutorial/fastapi/session-with-dependency.md

Use this pattern to inject the SQLModel session dependency into FastAPI path operations. The Annotated type with Depends(get_session) replaces the previous with block.

```Python
session: Annotated[Session, Depends(get_session)]
```
