# clickhouse — clickhouse-connect query insert merge tree sql

- Category: IDE_DB_Search_Queues
- Library ID: /clickhouse/clickhouse-connect
- Source: Context7 MCP

### Basic ORM model with MergeTree and Session

Source: https://github.com/clickhouse/clickhouse-connect/blob/main/docs/sqlalchemy.mdx

Defines a declarative ORM model using clickhouse-connect SQLAlchemy types and a MergeTree table engine. Creates the table and inserts rows via a Session. Note the schema is set through MetaData(schema="example_db").

```python
import sqlalchemy as db
from sqlalchemy import MetaData
from sqlalchemy.orm import Session, declarative_base

from clickhouse_connect.cc_sqlalchemy.datatypes.sqltypes import String, UInt32
from clickhouse_connect.cc_sqlalchemy.ddl.tableengine import MergeTree

Base = declarative_base(metadata=MetaData(schema="example_db"))


class User(Base):
    __tablename__ = "users"
    __table_args__ = (MergeTree(order_by=["id"]),)

    id = db.Column(UInt32, primary_key=True)
    name = db.Column(String)


Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(User(id=13, name="user_1"))
    session.bulk_save_objects([User(id=79, name="user_2")])
    session.commit()
```

--------------------------------

### Run SQL command with client.command

Source: https://github.com/clickhouse/clickhouse-connect/blob/main/docs/index.mdx

Executes a ClickHouse SQL command using the client's command method. This example creates a table with a MergeTree engine.

```python
client.command(
    "CREATE TABLE new_table "
    "(key UInt32, value String, metric Float64) "
    "ENGINE MergeTree ORDER BY key"
)
```

--------------------------------

### Client.insert

Source: https://github.com/clickhouse/clickhouse-connect

Inserts data into a table.

```APIDOC
## Client.insert

### Description
Inserts data into a table.

### Method
method

### Signature
`client.insert(table, data, column_names)`

### Parameters
- **table** (str) - Required - Table name
- **data** (list) - Required - List of rows to insert
- **column_names** (list) - Required - Column names

### Request Example
```python
client.insert(
    "events",
    [("2024-01-01 00:00:00", "https://example.com"), ("2024-01-01 00:00:01", "https://example.org")],
    column_names=["ts", "url"],
)
```
```

--------------------------------

### Create table from PyArrow schema with create_table_from_arrow_schema

Source: https://github.com/clickhouse/clickhouse-connect/blob/main/docs/advanced-inserting.mdx

Builds a CREATE TABLE statement from a PyArrow schema, creating non-nullable ClickHouse columns. Raises TypeError for unsupported Arrow types. Column names are quoted; table_name, engine, and engine_params are inserted as SQL fragments.

```python
import clickhouse_connect
import pyarrow as pa

from clickhouse_connect.driver.ddl import create_table_from_arrow_schema

client = clickhouse_connect.get_client()
schema = pa.schema(
    [
        ("id", pa.uint32()),
        ("name", pa.string()),
        ("event_time", pa.timestamp("ms", tz="UTC")),
    ]
)
ddl = create_table_from_arrow_schema(
    table_name="arrow_events",
    schema=schema,
    engine="MergeTree",
    engine_params={"ORDER BY": "id"},
)
client.command(ddl)
```

--------------------------------

### Insert with explicit column types

Source: https://github.com/clickhouse/clickhouse-connect/blob/main/docs/driver-api.mdx

Inserts data while providing explicit ClickHouse type names via column_type_names, avoiding a DESCRIBE query to the server.

```python
import clickhouse_connect

client = clickhouse_connect.get_client()

# Useful when you want to avoid a DESCRIBE query to the server
data = [
    [13, "user_1", 25],
    [79, "user_2", 30],
]

client.insert(
    "users",
    data,
    column_names=["id", "name", "age"],
    column_type_names=["UInt32", "String", "UInt8"],
)
```
