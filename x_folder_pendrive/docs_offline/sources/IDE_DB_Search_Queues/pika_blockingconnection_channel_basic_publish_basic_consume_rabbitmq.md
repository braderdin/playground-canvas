# pika — BlockingConnection channel basic_publish basic_consume rabbitmq

- Category: IDE_DB_Search_Queues
- Library ID: /pika/pika
- Source: Context7 MCP

### Consume messages with BlockingChannel.basic_consume and acknowledge them

Source: https://github.com/pika/pika/blob/main/docs/examples/blocking_consume.md

Registers a callback with `BlockingChannel.basic_consume` that prints the delivery tag and body, then acknowledges each message with `basic_ack`. The example declares a durable queue (required by RabbitMQ 4.3), publishes one message, and starts consuming until a KeyboardInterrupt stops it.

```python
import pika


def on_message(channel, method_frame, header_frame, body):
    print(method_frame.delivery_tag)
    print(body)

    channel.basic_ack(delivery_tag=method_frame.delivery_tag)


connection = pika.BlockingConnection()
channel = connection.channel()

# Declare the queue we are about to consume from, so the example is
# self-contained. `durable=True` is required by RabbitMQ 4.3; see
# examples/README.md.
channel.queue_declare(queue='test', durable=True)

# Publish one message so there is something for `on_message` to receive.
channel.basic_publish(exchange='', routing_key='test', body=b'Hello World!')

channel.basic_consume('test', on_message)
try:
    channel.start_consuming()
except KeyboardInterrupt:
    channel.stop_consuming()
connection.close()
```

--------------------------------

### basic_publish

Source: https://github.com/pika/pika/blob/main/docs/modules/adapters/blocking.md

Publishes a message to the channel with the given exchange, routing key, and body.

```APIDOC
## basic_publish

### Description
Publish to the channel with the given exchange, routing key, and body.

### Method
basic_publish

### Signature
```python
def BlockingChannel.basic_publish(self, exchange: str, routing_key: str, body: bytes, properties: pika.spec.BasicProperties | None=None, mandatory: bool=False) -> None
```

### Parameters
- **exchange** (str) - Required - The exchange to publish to.
- **routing_key** (str) - Required - The routing key to use.
- **body** (bytes) - Required - The message body.
- **properties** (pika.spec.BasicProperties | None) - Optional - Message properties.
- **mandatory** (bool) - Optional - If True, the message is returned if it cannot be routed.

### Response
None
```

--------------------------------

### Consume messages over TLS with BlockingConnection and server_hostname

Source: https://github.com/pika/pika/blob/main/docs/examples/blocking_consume.md

Connects to RabbitMQ over TLS using pika.BlockingConnection, verifying the certificate against 'localhost' instead of the dialed IP. Requires a client certificate because the broker sets ssl_options.fail_if_no_peer_cert. Declares a durable queue, publishes a test message, and consumes with manual acknowledgments.

```python
import ssl
from pathlib import Path

import pika

_certs = Path(__file__).resolve().parent.parent / 'tests' / 'certs'

context = ssl.create_default_context(cafile=str(_certs / 'ca_certificate.pem'))
context.verify_mode = ssl.CERT_REQUIRED
context.load_cert_chain(str(_certs / 'client_certificate.pem'),
                        str(_certs / 'client_key.pem'))

parameters = pika.ConnectionParameters(
    # An address the certificate does not name.
    host='127.0.0.1',
    port=5671,
    heartbeat=150,
    # Verify against the name the certificate actually carries. Passing
    # '127.0.0.1' here instead, or letting it default to `host`, fails.
    ssl_options=pika.SSLOptions(context, server_hostname='localhost'),
    virtual_host='/',
    channel_max=10,
    credentials=pika.PlainCredentials('guest', 'guest'),
    client_properties={
        'connection_name': 'Pika connection with TLS, channel_max'
    })


def on_message(channel, method_frame, _header_frame, body):
    print(method_frame.delivery_tag)
    print(body)
    print()
    channel.basic_ack(delivery_tag=method_frame.delivery_tag)


connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# `durable=True` is required by RabbitMQ 4.3; see examples/README.md.
channel.queue_declare(queue='test', durable=True)

# Publish one message so there is something for `on_message` to receive.
channel.basic_publish(exchange='', routing_key='test', body=b'Hello World!')

channel.basic_consume('test', on_message)
try:
    channel.start_consuming()
except KeyboardInterrupt:
    channel.stop_consuming()
connection.close()
```

--------------------------------

### BlockingChannel.basic_consume

Source: https://github.com/pika/pika/blob/main/docs/modules/adapters/blocking.md

Sends the AMQP command Basic.Consume to the broker and binds messages for the consumer_tag to the consumer callback.

```APIDOC
## BlockingChannel.basic_consume

### Description
Sends the AMQP command Basic.Consume to the broker and binds messages for the consumer_tag to the consumer callback. If you do not pass in a consumer_tag, one will be automatically generated for you. Returns the consumer tag.

### Method
method

### Signature
```python
def BlockingChannel.basic_consume(self, queue: str, on_message_callback: Callable[[BlockingChannel, pika.spec.Basic.Deliver, pika.spec.BasicProperties, bytes], None], auto_ack: bool=False, exclusive: bool=False, consumer_tag: str | None=None, arguments: dict[str, Any] | None=None) -> str
```

### Parameters
- **queue** (str) - Required - The queue to consume from.
- **on_message_callback** (Callable) - Required - The callback for incoming messages.
- **auto_ack** (bool) - Optional - Whether to automatically acknowledge messages.
- **exclusive** (bool) - Optional - Whether the consumer is exclusive.
- **consumer_tag** (str | None) - Optional - The consumer tag.
- **arguments** (dict[str, Any] | None) - Optional - Additional arguments.

### Returns
- **str** - The consumer tag.
```

--------------------------------

### BlockingChannel.basic_publish — RPC-style blocked publish

Source: https://github.com/pika/pika/blob/main/pika/adapters/blocking_connection.py

basic_publish is an RPC: in publisher-acknowledgments mode it blocks via `_flush_output(self._message_confirmation_result.is_ready)` until the broker replies with Basic.Ack/Basic.Nack (raising NackError/UnroutableError), and in non-confirm mode it simply flushes output back to the broker.

```python
    def basic_publish(self,
                      exchange: str,
                      routing_key: str,
                      body: bytes | str,
                      properties: pika.spec.BasicProperties | None = None,
                      mandatory: bool = False) -> None:
        """
        Publish to the channel with the given exchange, routing key, and body.

        For more information on basic_publish and what the parameters do, see:

            https://www.rabbitmq.com/amqp-0-9-1-reference.html#basic.publish

        NOTE: mandatory may be enabled even without delivery
          confirmation, but in the absence of delivery confirmation the
          synchronous implementation has no way to know how long to wait for
          the Basic.Return.

        :param exchange: The exchange to publish to
        :param routing_key: The routing key to bind on
        :param body: The message body; empty string if no body
        :param properties: message properties
        :param mandatory: The mandatory flag

        :raises UnroutableError: raised when a message published in
            publisher-acknowledgments mode (see
            `BlockingChannel.confirm_delivery`) is returned via `Basic.Return`
            followed by `Basic.Ack`.
        :raises NackError: raised when a message published in
            publisher-acknowledgements mode is Nack'ed by the broker. See
            `BlockingChannel.confirm_delivery`.
        """
        if self._delivery_confirmation:
            # In publisher-acknowledgments mode
            with self._message_confirmation_result:
                self._impl.basic_publish(exchange=exchange,
                                         routing_key=routing_key,
                                         body=body,
                                         properties=properties,
                                         mandatory=mandatory)

                self._flush_output(self._message_confirmation_result.is_ready)
                conf_method = (
                    self._message_confirmation_result.value.method_frame.method)

                if isinstance(conf_method, pika.spec.Basic.Nack):
                    # Broker was unable to process the message due to internal
                    # error
                    LOGGER.warning(
                        "Message was Nack'ed by broker: nack=%r; channel=%s; "
                        "exchange=%s; routing_key=%s; mandatory=%r; ",
                        conf_method, self.channel_number, exchange, routing_key,
                        mandatory)
                    if self._puback_return is not None:
                        returned_messages: list[ReturnedMessage] = [
                            self._puback_return
                        ]
                        self._puback_return = None
                    else:
                        returned_messages = []
                    raise exceptions.NackError(returned_messages)

                assert isinstance(conf_method,
                                  pika.spec.Basic.Ack), (conf_method)

                if self._puback_return is not None:
                    # Unroutable message was returned
                    messages = [self._puback_return]
                    self._puback_return = None
                    raise exceptions.UnroutableError(messages)
        else:
            # In non-publisher-acknowledgments mode
            self._impl.basic_publish(exchange=exchange,
                                     routing_key=routing_key,
                                     body=body,
                                     properties=properties,
                                     mandatory=mandatory)
            self._flush_output()
```
