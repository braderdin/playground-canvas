# strawberry-graphql — subscriptions dataloader context permissions fastapi

- Category: API_Specs_OpenAPI_GraphQL
- Library ID: /strawberry-graphql/strawberry
- Source: Context7 MCP

### Read token from info.context in SSE subscription resolver

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/general/subscriptions.md

In the subscription resolver, read the token from info.context and validate it. If authentication fails, raise an exception. This example shows a count subscription that yields numbers every 0.5 seconds.

```python
import asyncio
from typing import AsyncGenerator

import strawberry

from .auth import authenticate_token


@strawberry.type
class Subscription:
    @strawberry.subscription
    async def count(
        self, info: strawberry.Info, target: int = 100
    ) -> AsyncGenerator[int, None]:
        token = info.context["token"]
        if not authenticate_token(token):
            raise Exception("Forbidden!")

        for i in range(target):
            yield i
            await asyncio.sleep(0.5)
```

--------------------------------

### context_getter

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/integrations/fastapi.md

The `context_getter` option allows you to provide a custom context object that
can be used in your resolver. `context_getter` is a
[FastAPI dependency](https://fastapi.tiangolo.com/tutorial/dependencies/) and
can inject other dependencies if you so wish.

There are two options at your disposal here:

1. Define your custom context as a dictionary,
2. Define your custom context as a class.

If no context is supplied, then the default context returned is a dictionary
containing the request, the response, and any background tasks.

However, you can define a class-based custom context inline with
[FastAPI practice](https://fastapi.tiangolo.com/tutorial/dependencies/classes-as-dependencies/).
If you choose to do this, you must ensure that your custom context class
inherits from `BaseContext` or an `InvalidCustomContext` exception is raised.

--------------------------------

### Access authenticated user in resolver with FastAPI context

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/guides/authentication.md

Shows a type-safe way to access the authenticated user in resolvers using a custom context dataclass. The Context class reads the Authorization header and calls your_authorization_service.authorize. The GraphQLRouter is mounted on a FastAPI app with a context_getter.

```python
from functools import cached_property

import strawberry
from fastapi import FastAPI
from strawberry.fastapi import BaseContext, GraphQLRouter


@strawberry.type
class User: ...  # This is just a stub for an actual user object


class Context(BaseContext):
    @cached_property
    def user(self) -> User | None:
        if not self.request:
            return None

        authorization = self.request.headers.get("Authorization", None)
        # Your domain-specific authentication logic would go here
        return your_authorization_service.authorize(authorization)


@strawberry.type
class Query:
    @strawberry.field
    def get_authenticated_user(self, info: strawberry.Info[Context]) -> User | None:
        return info.context.user


async def get_context() -> Context:
    return Context()


schema = strawberry.Schema(Query)


graphql_app = GraphQLRouter(
    schema,
    context_getter=get_context,
)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
```

--------------------------------

### Authenticate SSE subscriptions with get_context

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/general/subscriptions.md

Use the integration's get_context hook to authenticate SSE subscriptions. The context can include the request and response objects, and you can read headers like Authorization. This is similar to how you would authenticate queries and mutations.

```python
from starlette.requests import Request
from starlette.responses import Response

from strawberry.asgi import GraphQL


class AuthenticatedGraphQL(GraphQL):
    async def get_context(self, request: Request, response: Response):
        return {
            "request": request,
            "response": response,
            "token": request.headers.get("Authorization"),
        }
```

--------------------------------

### Usage with context

Source: https://github.com/strawberry-graphql/strawberry/blob/main/docs/guides/dataloaders.md

As you have seen in the code above, the dataloader is instantiated outside the
resolver, since we need to share it between multiple resolvers or even between
multiple resolver calls. However this is a not a recommended pattern when using
your schema inside a server because the dataloader will cache results for as
long as the server is running.

Instead a common pattern is to create the dataloader when creating the GraphQL
context so that it only caches results with a single request. Let's see an
example of this using our ASGI view:

You can now run the example above with any ASGI server, you can read
[ASGI](../integrations/asgi.md)) to get more details on how to run the app. In
case you choose uvicorn you can install it with

and then, assuming we named our file above `schema.py` we start the app with
