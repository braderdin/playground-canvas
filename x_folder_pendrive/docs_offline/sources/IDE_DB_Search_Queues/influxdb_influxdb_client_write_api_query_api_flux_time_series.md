# influxdb — influxdb-client write_api query_api flux time series

- Category: IDE_DB_Search_Queues
- Library ID: /websites/influxdata_influxdb
- Source: Context7 MCP

### Query data from InfluxDB with Python

Source: https://docs.influxdata.com/influxdb/v2/api-guide/client-libraries/python/

## Query data from InfluxDB with Python

1. Instantiate the **query client**.

   ```
   query_api = client.query_api()
   ```

2. Create a Flux query, and then format it as a Python string.

   ```
   query = 'from(bucket:"my-bucket")\n   |> range(start: -10m)\n   |> filter(fn:(r) => r._measurement == "my_measurement")\n   |> filter(fn:(r) => r.location == "Prague")\n   |> filter(fn:(r) => r._field == "temperature")'
   ```

   The query client sends the Flux query to InfluxDB and returns a Flux object with a table structure.

3. Pass the `query()` method two named parameters:`org` and `query`.

   ```
   result = query_api.query(org=org, query=query)
   ```

4. Iterate through the tables and records in the Flux object.

   * Use the `get_value()` method to return values.
   * Use the `get_field()` method to return fields.

   ```
   results = []
   for table in result:
     for record in table.records:
       results.append((record.get_field(), record.get_value()))

   print(results)
   [(temperature, 25.3)]
   ```

**The Flux object provides the following methods for accessing your data:**

* `get_measurement()`: Returns the measurement name of the record.
* `get_field()`: Returns the field name.
* `get_value()`: Returns the actual field value.
* `values`: Returns a map of column values.
* `values.get("<your tag>")`: Returns a value from the record for given column.
* `get_time()`: Returns the time of the record.
* `get_start()`: Returns the inclusive lower time bound of all records in the current table.
* `get_stop()`: Returns the exclusive upper time bound of all records in the current table.

### Complete example query script

```python
import influxdb_client
from influxdb_client.client.write_api import SYNCHRONOUS

bucket = "<my-bucket>"
org = "<my-org>"
token = "<my-token>"
# Store the URL of your InfluxDB instance
url="http://localhost:8086"

client = influxdb_client.InfluxDBClient(
    url=url,
    token=token,
    org=org
)

# Query script
query_api = client.query_api()
query = 'from(bucket:"my-bucket")\n|> range(start: -10m)\n|> filter(fn:(r) => r._measurement == "my_measurement")\n|> filter(fn:(r) => r.location == "Prague")\n|> filter(fn:(r) => r._field == "temperature")'
result = query_api.query(org=org, query=query)
results = []
for table in result:
    for record in table.records:
        results.append((record.get_field(), record.get_value()))

print(results)
[(temperature, 25.3)]
```

For more information, see the [Python client README on GitHub](https://github.com/influxdata/influxdb-client-python).

--------------------------------

### Write telemetry data to InfluxDB with write_measurements()

Source: https://docs.influxdata.com/influxdb/v2/api-guide/tutorials/python/

Defines a function that generates simulated weather data and writes it to InfluxDB using the client library. It initializes a WriteAPI instance, creates a Point with the 'environment' measurement, and sends it via the write method. The function returns the device_id on success or None on failure.

```python
def write_measurements(device_id):
    influxdb_client = InfluxDBClient(url=config.get('APP', 'INFLUX_URL'),
                                     token=config.get('APP', 'INFLUX_TOKEN'),
                                     org=config.get('APP', 'INFLUX_ORG'))
    write_api = influxdb_client.write_api(write_options=SYNCHRONOUS)
    virtual_device = Sensor()
    coord = virtual_device.geo()
    point = Point("environment") \
        .tag("device", device_id) \
        .tag("TemperatureSensor", "virtual_bme280") \
        .tag("HumiditySensor", "virtual_bme280") \
        .tag("PressureSensor", "virtual_bme280") \
        .field("Temperature", virtual_device.generate_measurement()) \
        .field("Humidity", virtual_device.generate_measurement()) \
        .field("Pressure", virtual_device.generate_measurement()) \
        .field("Lat", coord['latitude']) \
        .field("Lon", coord['latitude']) \
        .time(datetime.utcnow())
    print(f"Writing: {point.to_line_protocol()}")
    client_response = write_api.write(bucket=config.get('APP', 'INFLUX_BUCKET'), record=point)
    # write() returns None on success
    if client_response is None:
        # TODO Maybe also return the data that was written
        return device_id
    # Return None on failure
    return None
```

--------------------------------

### Pass org and query to the query() method

Source: https://docs.influxdata.com/influxdb/v2/api-guide/client-libraries/python/

Sends the Flux query to InfluxDB using the query client. The method requires the organization and the query string as named parameters.

```python
result = query_api.query(org=org, query=query)
```

--------------------------------

### Instantiate write client with SYNCHRONOUS

Source: https://docs.influxdata.com/influxdb/v2/api-guide/client-libraries/python/

Configure the write client using the write_api method with SYNCHRONOUS write options.

```python
write_api = client.write_api(write_options=SYNCHRONOUS)
```

--------------------------------

### Write data to InfluxDB with Python

Source: https://docs.influxdata.com/influxdb/v2/api-guide/client-libraries/python/

4. Instantiate a **write client** using the `client` object and the `write_api` method. Use the `write_api` method to configure the writer object.

   ```
   write_api = client.write_api(write_options=SYNCHRONOUS)
   ```
