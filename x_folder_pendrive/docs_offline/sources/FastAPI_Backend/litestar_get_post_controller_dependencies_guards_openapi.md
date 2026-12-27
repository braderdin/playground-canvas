# litestar — get post Controller dependencies guards OpenAPI

- Category: FastAPI_Backend
- Library ID: /litestar-org/litestar
- Source: Context7 MCP

### Guards > Guard scopes

Source: https://github.com/litestar-org/litestar/blob/main/docs/usage/security/guards.rst

Guards are part of Litestar's :ref:`layered architecture <usage/applications:layered architecture>` and can be declared
on all layers of the app - the Litestar instance, routers, controllers, and individual route handlers:

.. code-block:: python
   :caption: Declaring guards on different layers of the app


   def my_guard(connection: ASGIConnection, handler: BaseRouteHandler) -> None: ...


   # controller
   class UserController(Controller):
       path = "/user"
       guards = [my_guard]


   # router
   admin_router = Router(path="admin", route_handlers=[UserController], guards=[my_guard])

   # app


The placement of guards within the Litestar application depends on the scope and level of access control needed:

- Should restrictions apply to individual route handlers?
- Is the access control intended for all actions within a controller?
- Are you aiming to secure all routes managed by a specific router?
- Or do you need to enforce access control across the entire application?

As you can see in the above examples - ``guards`` is a :class:`list`. This means you can add **multiple** guards at
every layer. Unlike :doc:`dependencies </usage/dependency-injection>` , guards do not override each other but are
rather *cumulative*. This means that you can define guards on different layers of your app, and they will combine.

.. caution::

    If guards are placed at the controller or the app level, they **will** be executed on all ``OPTIONS`` requests as well.
    For more details, including a workaround, refer https://github.com/litestar-org/litestar/issues/2314.

--------------------------------

### Declare guards on different layers

Source: https://github.com/litestar-org/litestar/blob/main/docs/usage/security/guards.rst

Shows how to declare guards on controllers, routers, and the app level. Guards are cumulative and apply to all OPTIONS requests when placed at controller or app level.

```python
def my_guard(connection: ASGIConnection, handler: BaseRouteHandler) -> None: ...


# controller
class UserController(Controller):
    path = "/user"
    guards = [my_guard]


# router
admin_router = Router(path="admin", route_handlers=[UserController], guards=[my_guard])

# app
```

--------------------------------

### Dependency keyword arguments with Controller (dependencies.py)

Source: https://github.com/litestar-org/litestar/blob/main/docs/usage/dependency-injection.rst

Shows how to define a dependency that receives keyword arguments (like path parameters) and inject it into a controller's dependencies. The dependency is an async function that retrieves a user by ID.

```python
from litestar import Controller, patch
from litestar.di import NamedDependency
from litestar.params import FromPath
from pydantic import BaseModel, UUID4


class User(BaseModel):
    id: UUID4
    name: str


async def retrieve_db_user(user_id: FromPath[UUID4]) -> User: ...


class UserController(Controller):
    path = "/user"
    dependencies = {"user": retrieve_db_user}
```

--------------------------------

### AuthorController CRUD routes with repository dependencies

Source: https://github.com/litestar-org/litestar/blob/main/docs/tutorials/repository-tutorial/03-repository-controller.rst

Defines the AuthorController exposing five routes for interacting with the Author model. Uses dependency injection for the repository and includes list, create, and get operations with pagination and UUID path parameter.

```python
class AuthorController(Controller):
    """Author CRUD"""

    dependencies = {AuthorRepository: provide_authors_repo}

    @get(path="/authors")
    async def list_authors(
        self,
        authors_repo: TypeDependency[AuthorRepository],
        limit_offset: TypeDependency[filters.LimitOffset],
    ) -> OffsetPagination[Author]:
        """List authors."""
        results, total = await authors_repo.list_and_count(limit_offset)
        type_adapter = TypeAdapter(list[Author])
        return OffsetPagination[Author](
            items=type_adapter.validate_python(results),
            total=total,
            limit=limit_offset.limit,
            offset=limit_offset.offset,
        )

    @post(path="/authors")
    async def create_author(
        self,
        authors_repo: TypeDependency[AuthorRepository],
        data: JSONBody[AuthorCreate],
    ) -> Author:
        """Create a new author."""
        obj = await authors_repo.add(
            AuthorModel(**data.model_dump(exclude_unset=True, exclude_none=True)),
        )
        await authors_repo.session.commit()
        return Author.model_validate(obj)

    # we override the authors_repo to use the version that joins the Books in
    @get(path="/authors/{author_id:uuid}", dependencies={AuthorRepository: provide_author_details_repo})
    async def get_author(
        self,
        authors_repo: TypeDependency[AuthorRepository],
        author_id: Annotated[
            UUID,
            PathParameter(
                title="Author ID",
                description="The author to retrieve.",
            ),
        ],
    ) -> Author:
        """Get an existing author."""
        obj = await authors_repo.get(author_id)
        return Author.model_validate(obj)
```

--------------------------------

### FastAPI > Layered configuration

Source: https://github.com/litestar-org/litestar/blob/main/docs/onboarding/fastapi.rst

Litestar uses a layered architecture. The parts used to group routes can also be used
to hierarchically organize an application. Settings and configuration like
dependencies, exception handlers, guards, middleware, response cookies and headers,
lifecycle hooks, OpenAPI configuration and many more can be defined on any layer, and
will be merged upon registration.

The layers in hierarchical order are

1. Application (``Litestar``)
2. ``Router`` / ``Controller`` (these are on the same level and can be arbitrarily nested)
3. Handler (``BaseRouteHandler``)

When the same configuration is set on multiple layers, the value set closest to the
handler takes precedence.
