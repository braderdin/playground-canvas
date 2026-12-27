# kafka-python — KafkaProducer KafkaConsumer topic partition commit

- Category: IDE_DB_Search_Queues
- Library ID: /dpkp/kafka-python
- Source: Context7 MCP

### commit(offsets=None, timeout_ms=None)

Source: https://github.com/dpkp/kafka-python/blob/master/docs/apidoc/KafkaConsumer.rst

#### commit(offsets=None, timeout_ms=None)

Commit offsets to kafka, blocking until success or error.

This commits offsets only to Kafka. The offsets committed using this API
will be used on the first fetch after every rebalance and also on
startup. As such, if you need to store offsets in anything other than
Kafka, this API should not be used. To avoid re-processing the last
message read if a consumer is restarted, the committed offset should be
the next message your application should consume, i.e.: last_offset + 1.

Blocks until the commit succeeds, an unrecoverable error is encountered
(in which case it is thrown to the caller), or the timeout expires.

Currently only supports kafka-topic offset storage (not zookeeper).

* **Parameters:**
  * **offsets** (*dict* *,* *optional*) – {TopicPartition: OffsetAndMetadata} dict
    to commit with the configured group_id. Defaults to currently
    consumed offsets for all subscribed partitions.
  * **timeout_ms** (*numeric* *,* *optional*) – Maximum time in milliseconds to
    block. Defaults to default_api_timeout_ms.
* **Raises:**
  * **IncompatibleBrokerVersion** – if broker version < 0.8.1
  * **IllegalStateError** – if group_id is None
  * **KafkaTimeoutError** – if the commit does not complete within timeout_ms
        (default default_api_timeout_ms). Note that a timeout does not
        guarantee the commit did not happen – it may still take effect
        on the broker after this call returns.

--------------------------------

### KafkaConsumer - Manual Offset Commit

Source: https://github.com/dpkp/kafka-python/blob/master/docs/high_level.rst

Configures a KafkaConsumer with auto-commit disabled and manually commits offsets after processing each message. The next offset to read is committed.

```APIDOC
## KafkaConsumer - Manual Offset Commit

### Description
Configures a KafkaConsumer with auto-commit disabled and manually commits offsets after processing each message. The next offset to read is committed.

### Method
Constructor and commit()

### Endpoint
KafkaConsumer(topic, group_id, enable_auto_commit, bootstrap_servers) and consumer.commit(offsets)

### Parameters
#### Constructor Parameters
- **topic** (str) - Required - The topic to consume from.
- **group_id** (str) - Required - Consumer group identifier.
- **enable_auto_commit** (bool) - Required - Set to False to disable auto-commit.
- **bootstrap_servers** (list) - Required - List of Kafka broker addresses.

#### commit() Parameters
- **offsets** (dict) - Required - Mapping of TopicPartition to OffsetAndMetadata.

### Request Example
```python
from kafka import KafkaConsumer, OffsetAndMetadata, TopicPartition

consumer = KafkaConsumer('my-topic',
                         group_id='my-group',
                         enable_auto_commit=False,
                         bootstrap_servers=['localhost:9092'])
for message in consumer:
    process_message(message)
    tp = TopicPartition(message.topic, message.partition)
    consumer.commit({
        tp: OffsetAndMetadata(message.offset + 1, '', -1)
    })
```

### Response
#### Success Response
- **None** - Commit operation completes successfully.

#### Response Example
```python
# No return value
```
```

--------------------------------

### commit(offsets=None, timeout_ms=None)

Source: https://github.com/dpkp/kafka-python/blob/master/docs/apidoc/KafkaConsumer.rst

Commit offsets to kafka, blocking until success or error.

```APIDOC
## commit(offsets=None, timeout_ms=None)

### Description
Commit offsets to kafka, blocking until success or error. This commits offsets only to Kafka. The offsets committed using this API will be used on the first fetch after every rebalance and also on startup. As such, if you need to store offsets in anything other than Kafka, this API should not be used. To avoid re-processing the last message read if a consumer is restarted, the committed offset should be the next message your application should consume, i.e.: last_offset + 1. Blocks until the commit succeeds, an unrecoverable error is encountered (in which case it is thrown to the caller), or the timeout expires. Currently only supports kafka-topic offset storage (not zookeeper).

### Parameters
- **offsets** (dict, optional) - {TopicPartition: OffsetAndMetadata} dict to commit with the configured group_id. Defaults to currently consumed offsets for all subscribed partitions.
- **timeout_ms** (numeric, optional) - Maximum time in milliseconds to block. Defaults to default_api_timeout_ms.

### Raises
- **IncompatibleBrokerVersion** - if broker version < 0.8.1
- **IllegalStateError** - if group_id is None
- **KafkaTimeoutError** - if the commit does not complete within timeout_ms (default default_api_timeout_ms). Note that a timeout does not guarantee the commit did not happen – it may still take effect on the broker after this call returns.
```

--------------------------------

### High-Level Clients > KafkaConsumer

Source: https://github.com/dpkp/kafka-python/blob/master/docs/high_level.rst

# High-Level Clients

## KafkaConsumer

```python
from kafka import KafkaConsumer, OffsetAndMetadata, TopicPartition, JsonSerializer, DefaultSerializer

# To consume latest messages and auto-commit offsets
consumer = KafkaConsumer('my-topic',
                         group_id='my-group',
                         bootstrap_servers=['localhost:9092'])
for message in consumer:
    # message value and key are raw bytes -- decode if necessary!
    # e.g., for unicode: `message.value.decode('utf-8')`
    print ("%s:%d:%d: key=%s value=%s" % (message.topic, message.partition,
                                          message.offset, message.key,
                                          message.value))

# Manually commit offsets (disable auto-commit)
consumer = KafkaConsumer('my-topic',
                         group_id='my-group',
                         enable_auto_commit=False,
                         bootstrap_servers=['localhost:9092'])
for message in consumer:
    # process message
    process_message(message)
    # TopicPartition for this record
    tp = TopicPartition(message.topic, message.partition)
    # Note: When committing offsets manually, commit the next offset the consumer
    # should read. For example, after successfully processing a message at
    # offset 42, commit offset 43.
    consumer.commit({
        tp: OffsetAndMetadata(message.offset + 1, '', -1)
    })

# consume earliest available messages, don't commit offsets
KafkaConsumer(auto_offset_reset='earliest', enable_auto_commit=False)

# consume json messages
KafkaConsumer(value_deserializer=JsonSerializer())

# consume utf-8
KafkaConsumer(value_deserializer=DefaultSerializer())

# consume utf-16
KafkaConsumer(value_deserializer=DefaultSerializer('utf-16'))

# StopIteration if no message after 1sec
KafkaConsumer(consumer_timeout_ms=1000)

# Subscribe to a regex topic pattern
consumer = KafkaConsumer()
consumer.subscribe(pattern='^awesome.*')

# Use multiple consumers in parallel
# (run each on a different server / process / CPU)
consumer1 = KafkaConsumer('my-topic',
                          group_id='my-group',
                          bootstrap_servers='my.server.com')
consumer2 = KafkaConsumer('my-topic',
                          group_id='my-group',
                          bootstrap_servers='my.server.com')
```

There are many configuration options for the consumer class. See
[`KafkaConsumer`](apidoc/KafkaConsumer.md#kafka.KafkaConsumer) API documentation for more details.

--------------------------------

### committed

Source: https://github.com/dpkp/kafka-python/blob/master/docs/apidoc/KafkaConsumer.rst

#### committed(partition, metadata=False, timeout_ms=None)

Get the last committed offset for the given partition.

This offset will be used as the position for the consumer
in the event of a failure.

This call will block to do a remote call to get the latest committed
offsets from the server.

* **Parameters:**
  * **partition** ([*TopicPartition*](misc/TopicPartition.md#kafka.TopicPartition)) – The partition to check.
  * **metadata** (*bool* *,* *optional*) – If True, return OffsetAndMetadata struct
    instead of offset int. Default: False.
  * **timeout_ms** (*numeric* *,* *optional*) – Maximum time in milliseconds to
    block. Defaults to default_api_timeout_ms.
* **Returns:**
  The last committed offset (int or OffsetAndMetadata), or None if there was no prior commit.
* **Raises:**
  * **IncompatibleBrokerVersion** – if broker version < 0.8.1
  * **IllegalStateError** – if group_id is None
  * **TypeError** – if partition is not TopicPartition
  * **KafkaTimeoutError** – if the offsets are not fetched within timeout_ms
        (default default_api_timeout_ms).
  * **BrokerResponseError** – if OffsetFetchRequest raises an error.
