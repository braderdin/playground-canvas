# paho-mqtt — Client on_connect on_message subscribe publish tls

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /eclipse-paho/paho.mqtt.python
- Source: Context7 MCP

### TLS client setup with CA certificate and VERSION2 callbacks

Source: https://github.com/eclipse-paho/paho.mqtt.python/blob/master/examples/client_sub_opts.py

Shows the TLS branch of the command-line subscriber: picks the TLS port (8883), creates the client with CallbackAPIVersion.VERSION2, and configures TLS with the CA certificate file via mqttc.tls_set(ca_certs=args.cacerts, ...) with cert_reqs=ssl.CERT_REQUIRED. Combined with the on_connect callback in this file, which reports the CONNACK reason_code.

```python
port = args.port
if port is None:
    if usetls:
        port = 8883
    else:
        port = 1883

mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, args.clientid,clean_session = not args.disable_clean_session)

if usetls:
    if args.tls_version == "tlsv1.2":
       tlsVersion = ssl.PROTOCOL_TLSv1_2
    elif args.tls_version == "tlsv1.1":
       tlsVersion = ssl.PROTOCOL_TLSv1_1
    elif args.tls_version == "tlsv1":
       tlsVersion = ssl.PROTOCOL_TLSv1
    elif args.tls_version is None:
       tlsVersion = None
    else:
       print ("Unknown TLS version - ignoring")
       tlsVersion = None

    if not args.insecure:
        cert_required = ssl.CERT_REQUIRED
    else:
        cert_required = ssl.CERT_NONE

    mqttc.tls_set(ca_certs=args.cacerts, certfile=None, keyfile=None, cert_reqs=cert_required, tls_version=tlsVersion)

    if args.insecure:
        mqttc.tls_insecure_set(True)
```

--------------------------------

### VERSION2 on_connect and on_message signatures

Source: https://github.com/eclipse-paho/paho.mqtt.python/blob/master/src/paho/mqtt/client.py

The callback type aliases for CallbackAPIVersion.VERSION2: on_connect takes (client, userdata, connect_flags, reason_code, properties) and on_message takes (client, userdata, message), with the same signatures regardless of MQTT protocol version.

```python
CallbackOnConnect_v2 = Callable[["Client", Any, ConnectFlags, ReasonCode, Union[Properties, None]], None]
CallbackOnConnect = Union[CallbackOnConnect_v1, CallbackOnConnect_v2]
...
CallbackOnMessage = Callable[["Client", Any, "MQTTMessage"], None]
```

--------------------------------

### on_connect()

Source: https://github.com/eclipse-paho/paho.mqtt.python/blob/master/docs/index.rst

Called when the CONNACK from the broker is received. The call could be for a refused connection; check the reason_code to see if the connection is successful or rejected.

```APIDOC
## on_connect()

### Description
Called when the CONNACK from the broker is received. The call could be for a refused connection; check the reason_code to see if the connection is successful or rejected.

### Callback Signature
See the online documentation for the exact signature.

### Example
```python
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        print(f"Failed to connect: {reason_code}. loop_forever() will retry connection")
    else:
        # we should always subscribe from on_connect callback to be sure
        # our subscribed is persisted across reconnections.
        client.subscribe("$SYS/#")
```
```

--------------------------------

### CallbackAPIVersion.VERSION2 callback signatures

Source: https://github.com/eclipse-paho/paho.mqtt.python/blob/master/src/paho/mqtt/client.py

The docstrings of the on_connect, on_subscribe and on_disconnect properties declare the expected signatures when the client is created with CallbackAPIVersion.VERSION2: connect_callback(client, userdata, connect_flags, reason_code, properties), subscribe_callback(client, userdata, mid, reason_code_list, properties) and disconnect_callback(client, userdata, disconnect_flags, reason_code, properties) — i.e. MQTT v5 style flags/reason codes/properties are always used, independent of the MQTT protocol version.

```python
    @property
    def on_connect(self) -> CallbackOnConnect | None:
        """The callback called when the broker responds to our connection request.

        Expected signature for callback API version 2::

            connect_callback(client, userdata, connect_flags, reason_code, properties)

# ...
    @property
    def on_subscribe(self) -> CallbackOnSubscribe | None:
        """The callback called when the broker responds to a subscribe
        request.

        Expected signature for callback API version 2::

            subscribe_callback(client, userdata, mid, reason_code_list, properties)

# ...
    @property
    def on_disconnect(self) -> CallbackOnDisconnect | None:
        """The callback called when the client disconnects from the broker.

        Expected signature for callback API version 2::

            disconnect_callback(client, userdata, disconnect_flags, reason_code, properties)
```

--------------------------------

### Callbacks > Subscriber example

Source: https://github.com/eclipse-paho/paho.mqtt.python/blob/master/docs/index.rst

##### Subscriber example

```python
import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

def on_subscribe(client, userdata, mid, reason_code_list, properties):
    # Since we subscribed only for a single channel, reason_code_list contains
    # a single entry
    if reason_code_list[0].is_failure:
        print(f"Broker rejected you subscription: {reason_code_list[0]}")
    else:
        print(f"Broker granted the following QoS: {reason_code_list[0].value}")

def on_unsubscribe(client, userdata, mid, reason_code_list, properties):
    # Be careful, the reason_code_list is only present in MQTTv5.
    # In MQTTv3 it will always be empty
    if len(reason_code_list) == 0 or not reason_code_list[0].is_failure:
        print("unsubscribe succeeded (if SUBACK is received in MQTTv3 it success)")
    else:
        print(f"Broker replied with failure: {reason_code_list[0]}")
    client.disconnect()

def on_message(client, userdata, message):
    # userdata is the structure we choose to provide, here it's a list()
    userdata.append(message.payload)
    # We only want to process 10 messages
    if len(userdata) >= 10:
        client.unsubscribe("$SYS/#")

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        print(f"Failed to connect: {reason_code}. loop_forever() will retry connection")
    else:
        # we should always subscribe from on_connect callback to be sure
        # our subscribed is persisted across reconnections.
        client.subscribe("$SYS/#")

mqttc = mqtt.Client(CallbackAPIVersion.VERSION2)
mqttc.on_connect = on_connect
mqttc.on_message = on_message
mqttc.on_subscribe = on_subscribe
mqttc.on_unsubscribe = on_unsubscribe

mqttc.user_data_set([])
mqttc.connect("test.mosquitto.org")
mqttc.loop_forever()
print(f"Received the following message: {mqttc.user_data_get()}")
```
