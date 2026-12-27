# authlib — fastapi starlette oauth google login session

- Category: Social_Auth_ATProto_JWT
- Library ID: /websites/authlib_en
- Source: Context7 MCP

### FastAPI Google login routes using request

Source: https://docs.authlib.org/en/stable/oauth2/client/web/fastapi.html

Defines two routes: one to redirect to Google for authorization and another to handle the callback, using the request instance as required by Authlib's Starlette integration.

```python
from starlette.requests import Request

@app.get("/login/google")
async def login_via_google(request: Request):
    redirect_uri = request.url_for('auth_via_google')
    return await oauth.google.authorize_redirect(request, redirect_uri)

@app.get("/auth/google")
async def auth_via_google(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user = token['userinfo']
    return dict(user)
```

--------------------------------

### Create FastAPI app with SessionMiddleware

Source: https://docs.authlib.org/en/stable/oauth2/client/web/fastapi.html

Sets up a FastAPI application and adds Starlette's SessionMiddleware with a secret key to save temporary code and state in the session.

```python
from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI()
# we need this to save temporary code & state in session
app.add_middleware(SessionMiddleware, secret_key="some-random-string")
```

--------------------------------

### Create FastAPI app with SessionMiddleware

Source: https://docs.authlib.org/en/stable/oauth1/client/web/fastapi.html

Sets up a FastAPI application with SessionMiddleware to save temporary credentials in the session. Requires a secret key string.

```python
from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI()
# we need this to save temporary credential in session
app.add_middleware(SessionMiddleware, secret_key="some-random-string")
```

--------------------------------

### google.authorize_access_token

Source: https://docs.authlib.org/en/stable/oauth2/client/web/starlette.html

Exchanges the authorization code for an access token. This method is used to complete the OAuth 2.0 authorization flow and obtain the token.

```APIDOC
## google.authorize_access_token

### Description
Exchanges the authorization code for an access token. This method is used to complete the OAuth 2.0 authorization flow and obtain the token.

### Method
authorize_access_token

### Parameters
- **request** (Request) - Required - The Starlette request object

### Response
- **token** (dict) - The access token response, including `id_token` and `userinfo` for OpenID Connect

### Request Example
```python
@app.route('/auth/google')
async def authorize_google(request):
    google = oauth.create_client('google')
    token = await google.authorize_access_token(request)
    # do something with the token and userinfo
    return '...'
```
```

--------------------------------

### Register a remote app with oauth.register

Source: https://docs.authlib.org/en/stable/oauth2/client/web/starlette.html

Registers a remote OAuth 2.0 provider (e.g., Google) with client credentials. The Starlette registry uses HTTPX2 AsyncOAuth2Client as the backend, unlike Flask/Django which use Requests.

```python
oauth.register(
    'google',
    client_id='...',
    client_secret='...',
    ...
)
```
