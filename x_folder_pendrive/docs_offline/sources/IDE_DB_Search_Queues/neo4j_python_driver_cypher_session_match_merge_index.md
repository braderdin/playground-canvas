# neo4j — python driver cypher session match merge index

- Category: IDE_DB_Search_Queues
- Library ID: /neo4j/docs-drivers
- Source: Context7 MCP

### Create index on Person.name

Source: https://github.com/neo4j/docs-drivers/blob/dev/python-manual/modules/ROOT/pages/performance.adoc

Creates an index on the `name` property of `Person` nodes using the `CREATE INDEX` Cypher clause. Useful for queries that filter on this property.

```python
# Create an index on Person.name
driver.execute_query("CREATE INDEX person_name FOR (n:Person) ON (n.name)")
```

--------------------------------

### Performance > Create indexes

Source: https://github.com/neo4j/docs-drivers/blob/dev/go-manual/modules/ROOT/pages/performance.adoc

*Create indexes for properties that you often filter against*.
For example, if you often look up `Person` nodes by the `name` property, it is beneficial to create an index on `Person.name`.
You can create indexes with the `CREATE INDEX` Cypher clause, for both nodes and relationships.

For more information, see [Indexes for search performance]({neo4j-docs-base-uri}/cypher-manual/current/indexes-for-search-performance/).

--------------------------------

### Query graph with MATCH and Driver.execute_query()

Source: https://github.com/neo4j/docs-drivers/blob/dev/python-manual/modules/ROOT/partials/quickstart.adoc

Retrieve all Person nodes who know other persons using the Cypher MATCH clause with Driver.execute_query(). Loop through the returned records and print each as a dict, then print summary information including the query, record count, and time.

```python
records, summary, keys = driver.execute_query("""
    MATCH (p:Person)-[:KNOWS]->(:Person)
    RETURN p.name AS name
    """,
    database_="<database-name>",
)

# Loop through results and do something with them
for record in records:
    print(record.data())  # obtain record as dict

# Summary information
print("The query `{query}` returned {records_count} records in {time} ms.".format(
    query=summary.query, records_count=len(records),
    time=summary.result_available_after
))
```

--------------------------------

### Pass query parameters in a dictionary

Source: https://github.com/neo4j/docs-drivers/blob/dev/python-manual/modules/ROOT/pages/query-simple.adoc

Groups Cypher parameters in a dictionary and passes it via the parameters_ keyword argument. The MERGE query uses the $name placeholder. The database_ keyword argument specifies the target database.

```python
parameters = {
    "name": "Alice",
    "age": 42
}
driver.execute_query(
    "MERGE (:Person {name: $name})",
    parameters_=parameters,
    database_="<database-name>",
)
```

--------------------------------

### Execute query in a session with parameterized Cypher

Source: https://github.com/neo4j/docs-drivers/blob/dev/python-manual/modules/ROOT/pages/performance.adoc

Use parameters instead of string concatenation to avoid Cypher injection and improve performance. The first example uses a literal value, the second builds the query with a variable.

```python
with driver.session(database="<database-name>") as session:
    session.run("MATCH (p:Person {name: 'Alice'}) RETURN p")
    # or
    name = "Alice"
    session.run("MATCH (p:Person {name: '" + name + "'}) RETURN p")
```
