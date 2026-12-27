# graphql — schema query mutation resolver fragment variables

- Category: IDE_Languages_Build_Protocols
- Library ID: /graphql/graphql-spec
- Source: Context7 MCP

### All Variable Uses Defined > Explanatory Text

Source: https://github.com/graphql/graphql-spec/blob/main/spec/Section 5 -- Validation.md

Fragments complicate this rule. Any fragment transitively included by an
operation has access to the variables defined by that operation. Fragments can
appear within multiple operations and therefore variable usages must correspond
to variable definitions in all of those operations.

For example the following is valid:

```graphql example
query variableIsDefinedUsedInSingleFragment($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

since {isHouseTrainedFragment} is used within the context of the operation
{variableIsDefinedUsedInSingleFragment} and the variable is defined by that
operation.

On the other hand, if a fragment is included within an operation that does not
define a referenced variable, the document is invalid.

```graphql counter-example
query variableIsNotDefinedUsedInSingleFragment {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

This applies transitively as well, so the following also fails:

```graphql counter-example
query variableIsNotDefinedUsedInNestedFragment {
  dog {
    ...outerHouseTrainedFragment
  }
}

fragment outerHouseTrainedFragment on Dog {
  ...isHouseTrainedFragment
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

--------------------------------

### All Variable Uses Defined > Explanatory Text

Source: https://github.com/graphql/graphql-spec/blob/main/spec/Section 5 -- Validation.md

Variables must be defined in all operations in which a fragment is used.

```graphql example
query houseTrainedQueryOne($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

query houseTrainedQueryTwo($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

However the following does not validate:

```graphql counter-example
query houseTrainedQueryOne($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

query houseTrainedQueryTwoNotDefined {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

This is because {houseTrainedQueryTwoNotDefined} does not define a variable
${atOtherHomes} but that variable is used by {isHouseTrainedFragment} which is
included in that operation.

--------------------------------

### Valid: Variable Defined in Operation Used in Fragment

Source: https://github.com/graphql/graphql-spec/blob/main/spec/Section 5 -- Validation.md

Valid example where a fragment uses a variable defined by the operation that includes it.

```graphql
query variableIsDefinedUsedInSingleFragment($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```

--------------------------------

### Root Operation Types

Source: https://github.com/graphql/graphql-spec/blob/main/spec/Section 3 -- Type System.md

:: A schema defines the initial _root operation type_ for each kind of operation
it supports: query, mutation, and subscription; this determines the place in the
type system where those operations begin.

The {`query`} _root operation type_ must be provided and must be an Object type.

The {`mutation`} _root operation type_ is optional; if it is not provided, the
service does not support mutations. If it is provided, it must be an Object
type.

Similarly, the {`subscription`} _root operation type_ is also optional; if it is
not provided, the service does not support subscriptions. If it is provided, it
must be an Object type.

The {`query`}, {`mutation`}, and {`subscription`} root types must all be
different types if provided.

The fields on the {`query`} _root operation type_ indicate what fields are
available at the top level of a GraphQL query operation.

For example, this example operation:

```graphql example
query {
  myName
}
```

is only valid when the {`query`} _root operation type_ has a field named
"myName":

```graphql example
type Query {
  myName: String
}
```

Similarly, the following mutation is only valid if the {`mutation`} _root
operation type_ has a field named "setName".

```graphql example
mutation {
  setName(name: "Zuck") {
    newName
  }
}
```

When using the type system definition language, a document must include at most
one {`schema`} definition.

In this example, a GraphQL schema is defined with both a query and mutation
_root operation type_:

```graphql example
schema {
  query: MyQueryRootType
  mutation: MyMutationRootType
}

type MyQueryRootType {
  someField: String
}

type MyMutationRootType {
  setSomeField(to: String): String
}
```

--------------------------------

### Invalid: Fragment Used in Multiple Operations with Variable Not Defined

Source: https://github.com/graphql/graphql-spec/blob/main/spec/Section 5 -- Validation.md

Invalid example where a fragment is used in multiple operations but one operation does not define the required variable.

```graphql
query houseTrainedQueryOne($atOtherHomes: Boolean) {
  dog {
    ...isHouseTrainedFragment
  }
}

query houseTrainedQueryTwoNotDefined {
  dog {
    ...isHouseTrainedFragment
  }
}

fragment isHouseTrainedFragment on Dog {
  isHouseTrained(atOtherHomes: $atOtherHomes)
}
```
