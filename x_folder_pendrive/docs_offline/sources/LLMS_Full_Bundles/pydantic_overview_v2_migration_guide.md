# pydantic — overview v2 migration guide

- Category: LLMS_Full_Bundles
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### Migrating from Pydantic V1 to Pydantic V2

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

Pydantic V2 introduces a number of changes to the API, including some breaking changes.

This page provides a guide highlighting the most
important changes to help you migrate your code from Pydantic V1 to Pydantic V2.

--------------------------------

### Migration guide > Changes to `pydantic.BaseModel`

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

| Pydantic V1              | Pydantic V2              |
|--------------------------|--------------------------|
| `__fields__`             | `model_fields`           |
| `__private_attributes__` | `__pydantic_private__`   |
| `__validators__`         | `__pydantic_validator__` |
| `construct()`            | `model_construct()`      |
| `copy()`                 | `model_copy()`           |
| `dict()`                 | `model_dump()`           |
| `json_schema()`          | `model_json_schema()`    |
| `json()`                 | `model_dump_json()`      |
| `parse_obj()`            | `model_validate()`       |
| `update_forward_refs()`  | `model_rebuild()`        |

--------------------------------

### Migration guide

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

The following sections provide details on the most important changes in Pydantic V2.

--------------------------------

### Migrating from Pydantic V1 to Pydantic V2

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

!!! warning
    This guide covers the migration from Pydantic V1 to Pydantic V2, and is kept for reference.
    It does not cover the changes introduced in later major versions.

--------------------------------

### Moved in Pydantic V2

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

| Pydantic V1 | Pydantic V2 |
| --- | --- |
| `pydantic.BaseSettings` | [`pydantic_settings.BaseSettings`](#basesettings-has-moved-to-pydantic-settings) |
| `pydantic.color` | [`pydantic_extra_types.color`][pydantic_extra_types.color] |
| `pydantic.types.PaymentCardBrand` | [`pydantic_extra_types.PaymentCardBrand`](#color-and-payment-card-numbers-moved-to-pydantic-extra-types) |
| `pydantic.types.PaymentCardNumber` | [`pydantic_extra_types.PaymentCardNumber`](#color-and-payment-card-numbers-moved-to-pydantic-extra-types) |
| `pydantic.utils.version_info` | [`pydantic.version.version_info`][pydantic.version.version_info] |
| `pydantic.error_wrappers.ValidationError` | [`pydantic.ValidationError`][pydantic_core.ValidationError] |
| `pydantic.utils.to_camel` | [`pydantic.alias_generators.to_pascal`][pydantic.alias_generators.to_pascal] |
| `pydantic.utils.to_lower_camel` | [`pydantic.alias_generators.to_camel`][pydantic.alias_generators.to_camel] |
| `pydantic.PyObject` | [`pydantic.ImportString`][pydantic.types.ImportString] |
