# atproto — client login post feed python

- Category: Social_Auth_ATProto_JWT
- Library ID: /marshalx/atproto
- Source: Context7 MCP

### Sync client example: login, send post, and like

Source: https://github.com/marshalx/atproto/blob/main/README.md

Shows the basic usage of the sync client: login, create a post with a link using TextBuilder, send the post, and like it. Requires a valid handle and password.

```python
from atproto import Client, client_utils


def main():
    client = Client()
    profile = client.login('my-handle', 'my-password')
    print('Welcome,', profile.display_name)

    text = client_utils.TextBuilder().text('Hello World from ').link('Python SDK', 'https://atproto.blue')
    post = client.send_post(text)
    client.like(post.uri, post.cid)


if __name__ == '__main__':
    main()
```

--------------------------------

### Quickstart > Send a post

Source: https://github.com/marshalx/atproto/blob/main/docs/source/getting-started/quickstart.md

```python
client.send_post(text='Hello World from the Python SDK!')
```

Links, mentions, and hashtags are byte ranges over the text rather than markup, so building them by hand is fiddly. `TextBuilder` does it for you:

```python
from atproto import Client, client_utils

client = Client()
client.login('my-handle.bsky.social', 'my-app-password')

text = client_utils.TextBuilder().text('Hello World from ').link('Python SDK', 'https://atproto.blue')
post = client.send_post(text)
```

--------------------------------

### Quickstart: login, send post, and like with atproto

Source: https://github.com/marshalx/atproto/blob/main/docs/source/index.md

Shows the basic usage of the AT Protocol SDK for Python: creating a client, logging in with a handle and password, building rich text with TextBuilder, sending a post, and liking it. The example prints the user's display name after login.

```python
from atproto import Client, client_utils

client = Client()
profile = client.login('my-handle', 'my-password')
print('Welcome,', profile.display_name)

text = client_utils.TextBuilder().text('Hello World from ').link('Python SDK', 'https://atproto.blue')
post = client.send_post(text)
client.like(post.uri, post.cid)
```

--------------------------------

### Client.login (app password) vs Client.login_oauth (OAuth session)

Source: https://github.com/marshalx/atproto/blob/main/packages/atproto_client/client/client.py

Shows that atproto_client supports both: Client.login authenticates with a handle and app-specific password via com.atproto.server.create_session (or imports a session string), while Client.login_oauth attaches an OAuth AuthSession from the atproto_oauth package. OAuth is not done through Client.login.

```python
    def login(
        self,
        login: t.Optional[str] = None,
        password: t.Optional[str] = None,
        session_string: t.Optional[str] = None,
        auth_factor_token: t.Optional[str] = None,
        fetch_bsky_profile: bool = True,
    ) -> t.Optional['models.AppBskyActorDefs.ProfileViewDetailed']:
        """Authorize a client and get profile info.

        Args:
            login: Handle/username of the account.
            password: Main or app-specific password of the account.
# ...
        if session_string:
            session = self._import_session_string(session_string)
        elif login and password:
            session = self._get_and_set_session(login, password, auth_factor_token)
        else:
            raise ValueError('Either session_string or login and password should be provided.')
# ...
    def login_oauth(
        self, session: 'AuthSession', fetch_bsky_profile: bool = False
    ) -> t.Optional['models.AppBskyActorDefs.ProfileViewDetailed']:
        """Authorize a client with an OAuth session.
# ...
        self._session_dispatcher.set_auth_session(session)
```

--------------------------------

### Login with handle and password (sync and async)

Source: https://github.com/marshalx/atproto/blob/main/docs/source/guides/authentication.md

Log in to the AT Protocol using a handle and password. The sync version uses the Client class and the async version uses AsyncClient with await. Both call create_session under the hood.

```python
from atproto import Client

client = Client()
client.login('my-handle.bsky.social', 'my-password')

```

```python
from atproto import AsyncClient

client = AsyncClient()
await client.login('my-handle.bsky.social', 'my-password')

```
