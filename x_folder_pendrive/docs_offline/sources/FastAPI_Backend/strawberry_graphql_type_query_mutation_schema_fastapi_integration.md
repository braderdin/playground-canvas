# strawberry-graphql — type Query Mutation Schema fastapi integration

- Category: FastAPI_Backend
- Library ID: /strawberry-graphql/strawberry
- Source: Context7 MCP

### FastAPI GraphQLRouter integration example

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/integrations/fastapi.md

Create a Strawberry schema and mount it on a FastAPI app using GraphQLRouter. Note that Strawberry processes sync fields on the event loop, so use async def for concurrency.

```python
import strawberry

from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


@strawberry.type
class Query:
    @strawberry.field
    def hello(self) -> str:
        return "Hello World"


schema = strawberry.Schema(Query)

graphql_app = GraphQLRouter(schema)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
```

--------------------------------

### FastAPI integration with query batching

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/guides/query-batching.md

Complete FastAPI application enabling query batching with a `max_operations` limit of 5. The GraphQL endpoint is mounted at `/graphql`.

```python
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from strawberry.schema.config import StrawberryConfig


@strawberry.type
class Query:
    @strawberry.field
    def hello(self) -> str:
        return "Hello World"


schema = strawberry.Schema(
    Query,
    config=StrawberryConfig(batching_config={"max_operations": 5}),
)

graphql_app = GraphQLRouter(schema)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
```

--------------------------------

### Schema(Query, mutation=None, subscription=None, **kwargs)

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/types/schema.md

Creates a GraphQL schema by passing the root Query type, and optionally Mutation and Subscription types. This is the main entry point for defining a GraphQL API with Strawberry.

```APIDOC
## Schema(Query, mutation=None, subscription=None, **kwargs)

### Description
Creates a GraphQL schema by passing the root Query type, and optionally Mutation and Subscription types. This is the main entry point for defining a GraphQL API with Strawberry.

### Parameters
- **query** (Type) - Required - The root query Strawberry type. Usually called `Query`. A query type is always required when creating a Schema.
- **mutation** (Optional[Type]) - Optional - The root mutation type. Usually called `Mutation`.
- **subscription** (Optional[Type]) - Optional - The root subscription type. Usually called `Subscription`.
- **config** (Optional[StrawberryConfig]) - Optional - Pass a `StrawberryConfig` object to configure how the schema is generated.
- **types** (List[Type]) - Optional - List of extra types to register with the Schema that are not directly linked to from the root Query.
- **extensions** (List[Type[SchemaExtension]]) - Optional - List of extensions to add to your Schema.
- **exception_handlers** (Iterable[ExceptionHandler]) - Optional - List of handlers that convert expected Python exceptions into typed GraphQL union results.
- **scalar_overrides** (Optional[Dict[object, ScalarWrapper]]) - Optional - Override the implementation of the built in scalars.

### Example
```python
import strawberry


@strawberry.type
class Query:
    @strawberry.field
    def hello(self) -> str:
        return "Hello World"


schema = strawberry.Schema(Query)
```
```

--------------------------------

### root_value_getter

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/integrations/fastapi.md

Provides a custom root value for the schema. This is useful for setting a default root object for GraphQL queries.

```APIDOC
## root_value_getter

### Description
Provides a custom root value for the schema. This is useful for setting a default root object for GraphQL queries.

### Usage
Pass a callable that returns the root value to the `root_value_getter` parameter of `GraphQLRouter`.

### Request Example
```python
import strawberry

from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


async def get_root_value():
    return Query(name="Patrick")


@strawberry.type
class Query:
    name: str


schema = strawberry.Schema(Query)

graphql_app = GraphQLRouter(
    schema,
    root_value_getter=get_root_value,
)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
```
```

--------------------------------

### Custom root_value_getter for GraphQLRouter

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/integrations/fastapi.md

Provides a custom root value for the schema. The async get_root_value returns a Query with name 'Patrick', so requesting the name field returns 'Patrick'.

```python
import strawberry

from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


async def get_root_value():
    return Query(name="Patrick")


@strawberry.type
class Query:
    name: str


schema = strawberry.Schema(Query)

graphql_app = GraphQLRouter(
    schema,
    root_value_getter=get_root_value,
)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
```
