# authlib — oauth2 client token refresh fastapi

- Category: Social_Auth_ATProto_JWT
- Library ID: /authlib/authlib
- Source: Context7 MCP

### Manually refreshing tokens with refresh_token()

Source: https://github.com/authlib/authlib/blob/main/docs/oauth2/client/http/index.rst

Call refresh_token() manually to exchange a new access_token with the refresh_token.

```pycon
>>> token = restore_previous_token_from_database()
>>> new_token = client.refresh_token(token_endpoint, refresh_token=token['refresh_token'])
```

--------------------------------

### Define update_token callback and create session

Source: https://github.com/authlib/authlib/blob/main/docs/oauth2/client/http/index.rst

When the client refreshes automatically, it calls the update_token function given to the constructor. Use it to save the new token. The example shows a typical implementation using an OAuth2Token model.

```python
def update_token(token, refresh_token=None, access_token=None):
    if refresh_token:
        item = OAuth2Token.find(refresh_token=refresh_token)
    elif access_token:
        item = OAuth2Token.find(access_token=access_token)
    else:
        return

    item.access_token = token['access_token']
    item.refresh_token = token.get('refresh_token')
    item.expires_at = token['expires_at']
    item.save()

client = OAuth2Session(
    client_id, client_secret,
    token_endpoint=token_endpoint,
    update_token=update_token,
)
```

--------------------------------

### Automatically refreshing tokens with token_endpoint

Source: https://github.com/authlib/authlib/blob/main/docs/oauth2/client/http/index.rst

If OAuth2Session is created with the token_endpoint parameter, Authlib automatically refreshes the token when it has expired. By default, refresh occurs 60 seconds before actual expiry; control this with the leeway parameter.

```pycon
>>> openid_configuration = requests.get("https://example.org/.well-known/openid-configuration").json()
>>> session = OAuth2Session(
...     client_id, client_secret, token_endpoint=openid_configuration["token_endpoint"]
... )
```

--------------------------------

### Auto update token with update_token function

Source: https://github.com/authlib/authlib/blob/main/docs/oauth2/client/web/index.rst

Pass an update_token function to the OAuth registry to automatically refresh expired access tokens when a refresh_token is available. The function updates the stored token record with new access_token, refresh_token, and expires_at values.

```python
def update_token(name, token, refresh_token=None, access_token=None):
    if refresh_token:
        item = OAuth2Token.find(name=name, refresh_token=refresh_token)
    elif access_token:
        item = OAuth2Token.find(name=name, access_token=access_token)
    else:
        return

    # update old token
    item.access_token = token['access_token']
    item.refresh_token = token.get('refresh_token')
    item.expires_at = token['expires_at']
    item.save()

oauth = OAuth(update_token=update_token)
```

--------------------------------

### Refresh & Auto Update Token > Automatically refreshing tokens

Source: https://github.com/authlib/authlib/blob/main/docs/oauth2/client/http/index.rst

By default, the token will be refreshed 60 seconds before its actual expiry time, to avoid clock skew issues.
You can control this behaviour by setting the `leeway` parameter of the `OAuth2Session`
class.
