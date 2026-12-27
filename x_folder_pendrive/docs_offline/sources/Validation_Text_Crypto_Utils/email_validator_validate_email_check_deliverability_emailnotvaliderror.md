# email-validator — validate_email check_deliverability EmailNotValidError

- Category: Validation_Text_Crypto_Utils
- Library ID: /joshdata/python-email-validator
- Source: Context7 MCP

### Validate email address with check_deliverability

Source: https://github.com/joshdata/python-email-validator/blob/main/README.md

Validates an email address and normalizes it. Set check_deliverability=False for login forms to avoid DNS queries. The exception message is human-readable.

```python
from email_validator import validate_email, EmailNotValidError

email = "my+address@example.org"

try:

  # Check that the email address is valid. Turn on check_deliverability
  # for first-time validations like on account creation pages (but not
  # login pages).
  emailinfo = validate_email(email, check_deliverability=False)

  # After this point, use only the normalized form of the email address,
  # especially before going to a database query.
  email = emailinfo.normalized

except EmailNotValidError as e:

  # The exception message is human-readable explanation of why it's
  # not a valid (or deliverable) email address.
  print(str(e))
```

--------------------------------

### validate_email

Source: https://github.com/joshdata/python-email-validator

Validates an email address and returns a ValidatedEmail instance with normalized form and other information. Raises EmailNotValidError subclasses for syntax or deliverability failures, TypeError for invalid input types, and ValueError for conflicting arguments.

```APIDOC
## validate_email

### Description
Validates an email address and returns a ValidatedEmail instance with normalized form and other information. Raises EmailNotValidError subclasses for syntax or deliverability failures, TypeError for invalid input types, and ValueError for conflicting arguments.

### Method
Function call

### Endpoint
validate_email(email, *, check_deliverability=True, allow_display_name=False, timeout=None, dns_resolver=None, test_environment=False)

### Parameters
#### Arguments
- **email** (str or bytes) - Required - The email address to validate.
- **check_deliverability** (bool) - Optional - Whether to perform DNS deliverability checks. Defaults to True.
- **allow_display_name** (bool) - Optional - Whether to allow display names in the address. Defaults to False.
- **timeout** (float) - Optional - Timeout for DNS lookups.
- **dns_resolver** (object) - Optional - A DNS resolver object to use for deliverability checks.
- **test_environment** (bool) - Optional - Whether to use a test environment for DNS checks.

### Response
#### Success Response
Returns a ValidatedEmail instance with attributes: normalized, local_part, domain, ascii_email, ascii_local_part, ascii_domain, smtputf8, display_name, domain_address, mx, and mx_fallback_type (the last three only when applicable).

#### Error Handling
- **EmailNotValidError** - Base class of all validation failures.
- **EmailSyntaxError** - The address fails validation because of its form.
- **EmailUndeliverableError** - The domain passes syntax validation but DNS checks show it cannot receive email.
- **TypeError** - email is neither str nor bytes.
- **ValueError** - Passing both timeout and dns_resolver.

### Request Example
```python
from email_validator import validate_email

emailinfo = validate_email("my+address@example.org", check_deliverability=False)
print(emailinfo.normalized)     # "my+address@example.org"
print(emailinfo.ascii_email)    # same, since it is already ASCII
```

### Request Example
```python
from email_validator import validate_email, caching_resolver, EmailNotValidError

resolver = caching_resolver(timeout=10)

for raw in ["alice@example.com", "My Name <bob@example.org>", "not an address"]:
    try:
        info = validate_email(
            raw,
            allow_display_name=True,
            check_deliverability=True,
            dns_resolver=resolver,
        )
        print("valid:", info.normalized)
    except EmailNotValidError as e:
        print("invalid:", str(e))
```

### Request Example
```python
from email_validator import validate_email, EmailSyntaxError

try:
    info = validate_email(b"user@example.org", check_deliverability=False)
except EmailSyntaxError as e:
    print(str(e))  # e.g. if the bytes are not valid ASCII
```
```

--------------------------------

### validate_email(email, ...)

Source: https://github.com/joshdata/python-email-validator

The main entry point of the email-validator library. Given an email address and options, it returns a ValidatedEmail instance with information about the address if valid, or raises an EmailNotValidError if invalid.

```APIDOC
## validate_email(email, ...)

### Description
Given an email address, and some options, returns a ValidatedEmail instance with information about the address if it is valid or, if the address is not valid, raises an EmailNotValidError. This is the main function of the module.

### Signature
```python
def validate_email(
    email: str | bytes,
    /,  # prior arguments are positional-only
    *,  # subsequent arguments are keyword-only
    allow_smtputf8: Optional[bool] = None,
    allow_empty_local: Optional[bool] = None,
    allow_quoted_local: Optional[bool] = None,
    allow_domain_literal: Optional[bool] = None,
    allow_display_name: Optional[bool] = None,
    strict: Optional[bool] = None,
    check_deliverability: Optional[bool] = None,
    test_environment: Optional[bool] = None,
    globally_deliverable: Optional[bool] = None,
    timeout: Optional[int] = None,
    dns_resolver: Optional[_Resolver] = None
) -> ValidatedEmail:
```

### Parameters
- **email** (str | bytes) - Required - The email address to validate. Positional-only.
- **allow_smtputf8** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **allow_empty_local** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **allow_quoted_local** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **allow_domain_literal** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **allow_display_name** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **strict** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **check_deliverability** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **test_environment** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **globally_deliverable** (Optional[bool]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **timeout** (Optional[int]) - Optional - Keyword-only. Defaults to None, meaning use module-level default.
- **dns_resolver** (Optional[_Resolver]) - Optional - Keyword-only. Defaults to None, meaning use module-level default. _Resolver is a private alias for dns.resolver.Resolver.

### Returns
- **ValidatedEmail** - On success, returns a ValidatedEmail instance holding the normalized form of the address plus deliverability metadata.

### Errors
- **EmailSyntaxError** - Raised for problems in the form of the address.
- **EmailUndeliverableError** - Raised for failures of the DNS-based deliverability check.
- Both derive from **EmailNotValidError**.
```

--------------------------------

### Quick start

Source: https://github.com/joshdata/python-email-validator

## Quick start

```python
from email_validator import validate_email, EmailNotValidError

email = "my+address@example.org"

try:
    # Check that the email address is valid. Turn on check_deliverability
    # for first-time validations like on account creation pages (but not
    # login pages).
    emailinfo = validate_email(email, check_deliverability=False)

    # After this point, use only the normalized form of the email address,
    # especially before going to a database query.
    email = emailinfo.normalized

except EmailNotValidError as e:
    # The exception message is a human-readable explanation of why it's
    # not a valid (or deliverable) email address.
    print(str(e))
```

--------------------------------

### Usage guide > Validating an address

Source: https://github.com/joshdata/python-email-validator

```python
from email_validator import validate_email, EmailNotValidError

email = "my+address@example.org"

try:
    # Turn on check_deliverability for first-time validations like on
    # account creation pages (but not login pages).
    emailinfo = validate_email(email, check_deliverability=True)

    # After this point, use only the normalized form of the email address,
    # especially before going to a database query.
    email = emailinfo.normalized

except EmailNotValidError as e:
    # The exception message is human-readable explanation of why it's
    # not a valid (or deliverable) email address.
    print(str(e))
```

**Put the normalized form in your database** (the `normalized` field) and always
normalize before checking if an address is in your database. When using this in a login
form, set `check_deliverability` to `False` to avoid unnecessary DNS queries.
