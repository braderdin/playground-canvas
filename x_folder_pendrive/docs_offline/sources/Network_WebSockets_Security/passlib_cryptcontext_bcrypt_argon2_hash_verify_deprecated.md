# passlib — CryptContext bcrypt argon2 hash verify deprecated

- Category: Network_WebSockets_Security
- Library ID: /notypecheck/passlib
- Source: Context7 MCP

### CryptContext.verify_and_update

Source: https://github.com/notypecheck/passlib/blob/main/docs/api/passlib.context.md

Verifies a password and re-hashes it if needed, all in a single call.

```APIDOC
## CryptContext.verify_and_update

### Description
Verifies a password and re-hashes it if needed, all in a single call.

### Method
`CryptContext.verify_and_update(self, secret, hash, scheme=None, category=None, **kwds)`

### Parameters
- **secret** (str) - Required - The secret to verify.
- **hash** (str) - Required - The hash to verify against.
- **scheme** (str) - Optional - The scheme to use.
- **category** (str) - Optional - The category of the hash.
- **kwds** - Optional - Additional keyword arguments.

### Returns
- **tuple** - A tuple (verified, new_hash) where verified is a bool and new_hash is the updated hash or None.
```

--------------------------------

### Verify and update user password with user_pwd_context.verify_and_update

Source: https://github.com/notypecheck/passlib/blob/main/docs/guide/context-tutorial.md

Use this snippet to check a user's password and upgrade deprecated hashes in one call. Pass hash=None for missing accounts to simulate verification delay and avoid leaking account existence. The function returns (ok, new_hash); if new_hash is truthy, replace the stored hash.

```python
from myapp.model.security import user_pwd_context


def handle_user_login():

    #
    # ... other code ...
    #

    #
    # this example both checks the user's password AND upgrades deprecated hashes...
    #
    # vars:
    #   'hash' containing the specified user's hash.
    #   'secret' containing the putative password
    #   'category' containing a category assigned to the user account
    #
    # NOTE: if the user account is missing, or has no hash,
    #       you can pass ``hash=None`` to verify_and_update()
    #       mask this from the attacker by simulating the delay
    #       a real verification would have taken.
    #       hash=None will never verify.

    ok, new_hash = user_pwd_context.verify_and_update(secret, hash, category=category)
    if not ok:
        # ... password did not match. do mean things ...
        pass

    else:
        # ... password matched ...

        if new_hash:
            # old hash was deprecated by policy.

            # ... replace hash w/ new_hash for user account ...
            pass

        # ... do successful login actions ...
```

--------------------------------

### Deprecation & Hash Migration > Integrating Hash Migration

Source: https://github.com/notypecheck/passlib/blob/main/docs/guide/context-tutorial.md

Since this is a very common pattern, the CryptContext object provides a shortcut: the `verify_and_update()` method, which allows replacing the above skeleton code with the following that uses 2 fewer calls (and is much more efficient internally):

```python
hash = get_hash_from_user(user)
valid, new_hash = pass_ctx.verify_and_update(password, hash)
if valid:
    if new_hash:
        replace_user_hash(user, new_hash)
    do_successful_things()
else:
    reject_user_login()
```

--------------------------------

### Define a CryptContext with schemes and deprecated='auto'

Source: https://github.com/notypecheck/passlib/blob/main/docs/guide/quickstart.md

Creates a single CryptContext instance for the application, setting argon2 as the default scheme with additional support for reading legacy des_crypt hashes. The deprecated='auto' option automatically marks all but the first hasher in the list as deprecated.

```python
from passlib.context import CryptContext

# Create a single instance for your app
pwd_context = CryptContext(
    # Replace this list with the hash(es) you wish to support.
    # this example sets argon2 as the default, with additional support for reading legacy des_crypt hashes.
    schemes=["argon2", "des_crypt"],
    # Automatically mark all but first hasher in list as deprecated.
    deprecated="auto",
)
```

--------------------------------

### Deprecations > Crypt Context API Deprecations

Source: https://github.com/notypecheck/passlib/blob/main/docs/changelog/1.7.md

Applications which use passlib's `CryptContext` should not be greatly affected by this release; only one major deprecation was made:

- **[major]** To match the `PasswordHash` API changes above, the `CryptContext.encrypt()` method was renamed to `CryptContext.hash()`. A compatibility alias will remain until Passlib 2.0.

A fewer internal options and infrequently used features have been deprecated:

- **[minor]** `CryptContext.hash()`, `verify()`, `verify_and_update()`, and `needs_update()`: The ``scheme`` keyword is now deprecated; support will be removed in Passlib 2.0.
- **[minor]** `CryptContext.hash()`: Passing settings keywords to `hash()` such as ``rounds`` and ``salt`` is deprecated. Code should now get ahold of the default hasher, and invoke it explicitly:

  ```python
  # for example, calls that did this:
  context.hash(secret, rounds=1234)

  # should use this instead:
  context.handler().using(rounds=1234).hash(secret)
  ```

- **[minor]** The ``vary_rounds`` option has been deprecated, and will be removed in Passlib 2.0. It provided very little security benefit, and was judged not worth the additional code complexity it requires.
- **[minor]** The special wildcard ``all`` scheme name has been deprecated, and will be removed in Passlib 2.0. The only legitimate use was to support `vary_rounds`, which itself will be removed in 2.0.
