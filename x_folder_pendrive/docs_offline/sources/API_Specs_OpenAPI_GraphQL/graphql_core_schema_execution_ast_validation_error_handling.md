# graphql-core — schema execution ast validation error handling

- Category: API_Specs_OpenAPI_GraphQL
- Library ID: /graphql-python/graphql-core
- Source: Context7 MCP

### handle_field_error: how errors raised in resolvers become located GraphQLErrors

Source: https://github.com/graphql-python/graphql-core/blob/main/src/graphql/execution/executor.py

This executor method is invoked whenever a field resolver raises during execution. It converts the raw exception into a located GraphQLError tied to the field nodes and response path, then either re-raises it (non-null field propagation) or records it in collected_errors so the field resolves to null and the error appears in the formatted response.

```python
    def handle_field_error(
        self,
        raw_error: Exception,
        return_type: GraphQLOutputType,
        field_details_list: FieldDetailsList,
        path: Path,
    ) -> None:
        """Handle error properly according to the field type.

        :meta private:
        """
        error = located_error(raw_error, to_nodes(field_details_list), path.as_list())

        # If the field type is non-nullable, then it is resolved without any protection
        # from errors, however it still properly locates the error.
        if self.error_propagation and is_non_null_type(return_type):
            raise error

        # Otherwise, error protection is applied, logging the error and resolving a
        # null value for this field if one is encountered.
        self.collected_errors.add(error, path)
```

--------------------------------

### Validate a GraphQL query with validate()

Source: https://github.com/graphql-python/graphql-core/blob/main/docs/usage/validator.rst

Calls the validate() function with a schema and a parsed AST document to get a list of validation errors. The example query contains three errors: a non-string value for an ID, a misspelled field, and a missing subfield selection.

```python
from graphql import parse, validate

errors = validate(schema, parse("""
    {
      human(id: NEWHOPE) {
        name
        homePlace
        friends
      }
    }
    """))
```

--------------------------------

### Validation errors output

Source: https://github.com/graphql-python/graphql-core/blob/main/docs/usage/validator.rst

The list of GraphQLError objects returned by the validate() call, showing the three validation errors with their locations and messages.

```python
[GraphQLError(
    'String cannot represent a non string value: NEWHOPE',
    locations=[SourceLocation(line=3, column=17)]),
 GraphQLError(
    "Cannot query field 'homePlace' on type 'Human'."
     " Did you mean 'homePlanet'?",
     locations=[SourceLocation(line=5, column=9)]),
 GraphQLError(
    "Field 'friends' of type '[Character]' must have a selection of subfields."
     "  Did you mean 'friends { ... }'?",
     locations=[SourceLocation(line=6, column=9)])]
```

--------------------------------

### Executing Queries

Source: https://github.com/graphql-python/graphql-core/blob/main/docs/usage/queries.rst

Finally, let’s see what happens when we try to access the secret backstory of our hero:

```default
result = graphql_sync(schema, """
    {
      hero(episode: EMPIRE) {
        name
        secretBackstory
      }
    }
    """)
print(result)
```

While we get the name of the hero, the secret backstory fields remains empty, since its
resolver function raises an error. However, we get the error that has been raised by the
resolver in the `errors` attribute of the result:

```default
ExecutionResult(
    data={'hero': {'name': 'Luke Skywalker', 'secretBackstory': None}},
    errors=[GraphQLError('secretBackstory is secret.',
            locations=[SourceLocation(line=5, column=9)],
            path=['hero', 'secretBackstory'])])
```

--------------------------------

### Invalid variable values wrapped with original_error in coerce_variable_values

Source: https://github.com/graphql-python/graphql-core/blob/main/src/graphql/execution/values.py

Inside coerce_variable_values, if coerce_input_value returns Undefined for a variable (e.g. an invalid scalar value), the on_input_value_error callback re-raises each validation error as a new GraphQLError with the invalid-value message and attaches the original error via original_error=error, so the underlying exception survives for the invalid variable scalar value.

```python
        if input_is_nested_too_deeply(value, var_type):
            raise RecursionError
        coerced_value = coerce_input_value(value, var_type)
        if coerced_value is not Undefined:
            coerced[var_name] = coerced_value
        else:

            def on_input_value_error(
                error: GraphQLError,
                path: list[str | int],
                var_name: str = var_name,
                var_def_node: VariableDefinitionNode = var_def_node,
            ) -> None:
                on_error(
                    GraphQLError(
                        f"Variable '${var_name}' has invalid value"
                        f"{print_path_list(path)}: {error.message}",
                        var_def_node,
                        original_error=error,
                    )
                )

            validate_input_value(
                value, var_type, on_input_value_error, hide_suggestions
            )
```
