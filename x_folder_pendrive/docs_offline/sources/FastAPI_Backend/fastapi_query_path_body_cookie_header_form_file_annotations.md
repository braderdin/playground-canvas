# fastapi — query path body cookie header form file annotations

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Import File and Form with Annotated and non-Annotated variants

Source: https://fastapi.tiangolo.com/tutorial/request-forms-and-files/

Define files and form fields together using File and Form. The Annotated version is preferred; the non-Annotated version is an alternative.

```python
from typing import Annotated

from fastapi import FastAPI, File, Form, UploadFile

app = FastAPI()


@app.post("/files/")
async def create_file(
    file: Annotated[bytes, File()],
    fileb: Annotated[UploadFile, File()],
    token: Annotated[str, Form()],
):
    return {
        "file_size": len(file),
        "token": token,
        "fileb_content_type": fileb.content_type,
    }
```

```python
from fastapi import FastAPI, File, Form, UploadFile

app = FastAPI()


@app.post("/files/")
async def create_file(
    file: bytes = File(), fileb: UploadFile = File(), token: str = Form()
):
    return {
        "file_size": len(file),
        "token": token,
        "fileb_content_type": fileb.content_type,
    }
```

--------------------------------

### Request Parameters

Source: https://fastapi.tiangolo.com/reference/parameters/

Here's the reference information for the request parameters.

These are the special functions that you can put in _path operation function_ parameters or dependency functions with `Annotated` to get data from the request.

It includes:

- `Query()`
- `Path()`
- `Body()`
- `Cookie()`
- `Header()`
- `Form()`
- `File()`

You can import them all directly from `fastapi`:

--------------------------------

### Import Cookie and declare a cookie parameter

Source: https://fastapi.tiangolo.com/tutorial/cookie-params/

Import Cookie and declare a cookie parameter using the Annotated version (preferred) or the non-Annotated version with Cookie(default=None).

```python
from typing import Annotated

from fastapi import Cookie, FastAPI

app = FastAPI()


@app.get("/items/")
async def read_items(ads_id: Annotated[str | None, Cookie()] = None):
    return {"ads_id": ads_id}
```

```python
from fastapi import Cookie, FastAPI

app = FastAPI()


@app.get("/items/")
async def read_items(ads_id: str | None = Cookie(default=None)):
    return {"ads_id": ads_id}
```

--------------------------------

### fastapi.Cookie

Source: https://fastapi.tiangolo.com/reference/parameters/

Declare a cookie parameter in a FastAPI path operation function. This function is used to define cookie parameters with validation and metadata, similar to Query and Path parameters.

```APIDOC
## fastapi.Cookie

### Description
Declare a cookie parameter in a FastAPI path operation function. This function is used to define cookie parameters with validation and metadata, similar to Query and Path parameters.

### Signature
```python
Cookie(
    default=Undefined,
    *,
    default_factory=_Unset,
    alias=_Unset,
    alias_priority=_Unset,
    validation_alias=_Unset,
    serialization_alias=_Unset,
    title=_Unset,
    description=_Unset,
    gt=None,
    ge=None,
    lt=None,
    le=None,
    min_length=None,
    max_length=None,
    pattern=None,
    regex=None,
    discriminator=_Unset,
    strict=_Unset,
    validate_default=_Unset,
    union_mode=_Unset,
    fail_fast=_Unset,
    multiple_of=_Unset,
    allow_inf_nan=_Unset,
    max_digits=_Unset,
    decimal_places=_Unset,
    examples=_Unset,
    example=_Unset,
    openapi_examples=None,
    deprecated=_Unset,
    include_in_schema=True,
    json_schema_extra=_Unset
)
```

### Parameters
- **default** (Any) - Optional - Default value if the parameter field is not set. Default: `Undefined`.
- **default_factory** (Callable[[], Any] | None) - Optional - A callable to generate the default value. This doesn't affect `Path` parameters as the value is always required. The parameter is available only for compatibility. Default: `_Unset`.
- **alias** (str | None) - Optional - An alternative name for the parameter field. This will be used to extract the data and for the generated OpenAPI. It is particularly useful when you can't use the name you want because it is a Python reserved keyword or similar. Default: `_Unset`.
- **alias_priority** (int | None) - Optional - Priority of the alias. This affects whether an alias generator is used. Default: `_Unset`.
- **validation_alias** (str | AliasPath | AliasChoices | None) - Optional - 'Whitelist' validation step. The parameter field will be the single one allowed by the alias or set of aliases defined. Default: `_Unset`.
- **serialization_alias** (str | None) - Optional - 'Blacklist' validation step. The vanilla parameter field will be the single one of the alias' or set of aliases' fields and all the other fields will be ignored at serialization time. Default: `_Unset`.
- **title** (str | None) - Optional - Human-readable title. Default: `_Unset`.
- **description** (str | None) - Optional - Human-readable description. Default: `_Unset`.
- **gt** (float | None) - Optional - Greater than. If set, value must be greater than this. Only applicable to numbers. Default: `None`.
- **ge** (float | None) - Optional - Greater than or equal. If set, value must be greater than or equal to this. Only applicable to numbers. Default: `None`.
- **lt** (float | None) - Optional - Less than. If set, value must be less than this. Only applicable to numbers. Default: `None`.
- **le** (float | None) - Optional - Less than or equal. If set, value must be less than or equal to this. Only applicable to numbers. Default: `None`.
- **min_length** (int | None) - Optional - Minimum length for strings. Default: `None`.
- **max_length** (int | None) - Optional - Maximum length for strings. Default: `None`.
- **pattern** (str | Pattern[str] | None) - Optional - Regular expression pattern for strings, as a string or compiled pattern. Default: `None`.
- **regex** (str | None) - Optional - Deprecated in FastAPI 0.100.0 and Pydantic v2, use `pattern` instead. RegEx pattern for strings. Default: `None`.
- **discriminator** (str | Discriminator | None) - Optional - Field name or Pydantic `Discriminator` for selecting a tagged union member. Default: `_Unset`.
- **strict** (bool | None) - Optional - If `True`, strict validation is applied to the field. Default: `_Unset`.
- **validate_default** (bool | None) - Optional - Validate the default value. By default, defaults are not validated. Default: `_Unset`.
- **union_mode** (Literal['smart', 'left_to_right'] | None) - Optional - Strategy for validating unions. By default, Pydantic uses smart matching. Use `left_to_right` to try each type in order. Default: `_Unset`.
- **fail_fast** (bool | None) - Optional - Stop collection validation at the first invalid item instead of collecting all errors. Only applies to lists, tuples, sets, and frozensets. Default: `_Unset`.
- **multiple_of** (float | None) - Optional - Value must be a multiple of this. Only applicable to numbers. Default: `_Unset`.
- **allow_inf_nan** (bool | None) - Optional - Allow `inf`, `-inf`, `nan`. Only applicable to numbers. Default: `_Unset`.
- **max_digits** (int | None) - Optional - Maximum number of digits allowed for decimal values. Default: `_Unset`.
- **decimal_places** (int | None) - Optional - Maximum number of decimal places allowed for decimal values. Default: `_Unset`.
- **examples** (list[Any] | None) - Optional - Example values for this field. Read more about it in the FastAPI docs for Declare Request Example Data. Default: `_Unset`.
- **example** (Any) - Optional - Deprecated. Use `examples` instead. Default: `_Unset`.
- **openapi_examples** (dict[str, Example] | None) - Optional - OpenAPI-specific examples. Default: `None`.
- **deprecated** (bool | None) - Optional - Mark the parameter as deprecated. Default: `_Unset`.
- **include_in_schema** (bool) - Optional - Whether to include the parameter in the OpenAPI schema. Default: `True`.
- **json_schema_extra** (dict[str, Any] | None) - Optional - Extra JSON Schema properties to add to the parameter. Default: `_Unset`.

### Returns
A `Cookie` parameter object that can be used in FastAPI path operation functions to declare cookie parameters.
```

--------------------------------

### fastapi.Form

Source: https://fastapi.tiangolo.com/reference/parameters/

The `Form` function is used to declare form parameters in FastAPI path operations. It accepts a wide range of validation and metadata parameters, similar to `Query`, `Path`, and `Body`. The function returns a `params.Form` instance that FastAPI uses to process form data.

```APIDOC
## fastapi.Form

### Description
The `Form` function is used to declare form parameters in FastAPI path operations. It accepts a wide range of validation and metadata parameters, similar to `Query`, `Path`, and `Body`. The function returns a `params.Form` instance that FastAPI uses to process form data.

### Signature
```python
Form(
    default=Undefined,
    *,
    default_factory=_Unset,
    media_type="application/x-www-form-urlencoded",
    alias=_Unset,
    alias_priority=_Unset,
    validation_alias=_Unset,
    serialization_alias=_Unset,
    title=_Unset,
    description=_Unset,
    gt=None,
    ge=None,
    lt=None,
    le=None,
    min_length=None,
    max_length=None,
    pattern=None,
    regex=None,
    discriminator=_Unset,
    strict=_Unset,
    validate_default=_Unset,
    union_mode=_Unset,
    fail_fast=_Unset,
    multiple_of=_Unset,
    allow_inf_nan=_Unset,
    max_digits=_Unset,
    decimal_places=_Unset,
    example=_Unset,
    examples=_Unset,
    openapi_examples=None,
    deprecated=_Unset,
    include_in_schema=True,
    json_schema_extra=_Unset
)
```

### Parameters
- **default** (Any) - Default value if the parameter field is not set. Default: `Undefined`.
- **default_factory** (Callable[[], Any] | None) - A callable to generate the default value. This doesn't affect `Path` parameters as the value is always required. The parameter is available only for compatibility. Default: `_Unset`.
- **media_type** (str) - The media type of this parameter field. Changing it would affect the generated OpenAPI, but currently it doesn't affect the parsing of the data. Default: `'application/x-www-form-urlencoded'`.
- **alias** (str | None) - An alternative name for the parameter field. This will be used to extract the data and for the generated OpenAPI. It is particularly useful when you can't use the name you want because it is a Python reserved keyword or similar. Default: `_Unset`.
- **alias_priority** (int | None) - Priority of the alias. This affects whether an alias generator is used. Default: `_Unset`.
- **validation_alias** (str | AliasPath | AliasChoices | None) - 'Whitelist' validation step. The parameter field will be the single one allowed by the alias or set of aliases defined. Default: `_Unset`.
- **serialization_alias** (str | None) - 'Blacklist' validation step. The vanilla parameter field will be the single one of the alias' or set of aliases' fields and all the other fields will be ignored at serialization time. Default: `_Unset`.
- **title** (str | None) - Human-readable title. Default: `_Unset`.
- **description** (str | None) - Human-readable description. Default: `_Unset`.
- **gt** (float | None) - Greater than. If set, value must be greater than this. Only applicable to numbers. Default: `None`.
- **ge** (float | None) - Greater than or equal. If set, value must be greater than or equal to this. Only applicable to numbers. Default: `None`.
- **lt** (float | None) - Less than. If set, value must be less than this. Only applicable to numbers. Default: `None`.
- **le** (float | None) - Less than or equal. If set, value must be less than or equal to this. Only applicable to numbers. Default: `None`.
- **min_length** (int | None) - Minimum length for strings. Default: `None`.
- **max_length** (int | None) - Maximum length for strings. Default: `None`.
- **pattern** (str | Pattern[str] | None) - Regular expression pattern for strings, as a string or compiled pattern. Default: `None`.
- **regex** (str | None) - Deprecated in FastAPI 0.100.0 and Pydantic v2, use `pattern` instead. RegEx pattern for strings. Default: `None`.
- **discriminator** (str | None) - Parameter field name for discriminating the type in a tagged union. Default: `_Unset`.
- **strict** (bool | None) - If `True`, strict validation is applied to the field. Default: `_Unset`.
- **validate_default** (bool | None) - If `True`, the default value is validated. Default: `_Unset`.
- **union_mode** (Literal['smart', 'left_to_right'] | None) - The mode to use for union validation. Default: `_Unset`.
- **fail_fast** (bool | None) - If `True`, stops validation on the first error. Default: `_Unset`.
- **multiple_of** (float | None) - If set, value must be a multiple of this. Only applicable to numbers. Default: `_Unset`.
- **allow_inf_nan** (bool | None) - If `True`, allows `inf`, `-inf`, and `nan` values. Only applicable to numbers. Default: `_Unset`.
- **max_digits** (int | None) - Maximum number of digits allowed. Only applicable to numbers. Default: `_Unset`.
- **decimal_places** (int | None) - Maximum number of decimal places allowed. Only applicable to numbers. Default: `_Unset`.
- **example** (Any) - Example value for the parameter. Default: `_Unset`.
- **examples** (list[Any] | None) - List of examples for the parameter. Default: `_Unset`.
- **openapi_examples** (dict[str, Example] | None) - OpenAPI-specific examples. Default: `None`.
- **deprecated** (bool | None) - If `True`, the parameter is marked as deprecated. Default: `_Unset`.
- **include_in_schema** (bool) - If `False`, the parameter is excluded from the generated OpenAPI schema. Default: `True`.
- **json_schema_extra** (dict[str, Any] | Callable[[dict[str, Any]], None] | None) - Additional JSON Schema properties, or a callable that modifies the schema. Default: `_Unset`.

### Returns
- **Any** - A `params.Form` instance.
```
