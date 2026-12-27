# zeroconf — ServiceBrowser ServiceInfo register_service mdns python

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /python-zeroconf/python-zeroconf
- Source: Context7 MCP

### Build and register a service with TXT properties

Source: https://github.com/python-zeroconf/python-zeroconf

Creates a ServiceInfo with an address, port, TXT properties, and server name, then registers it with a Zeroconf instance. The properties dict is converted to a TXT payload.

```python
import socket
from zeroconf import ServiceInfo, Zeroconf

info = ServiceInfo(
    "_http._tcp.local.",
    "Demo Web Service._http._tcp.local.",
    addresses=[socket.inet_aton("127.0.0.1")],
    port=8080,
    properties={"path": "/", "version": "1.0"},
    server="demo-host.local.",
)
zc = Zeroconf()
zc.register_service(info)

```

--------------------------------

### Register a service with ServiceInfo and Zeroconf

Source: https://github.com/python-zeroconf/python-zeroconf

Register a service using ServiceInfo and Zeroconf. The example creates a ServiceInfo for a demo web service on port 8080, registers it, and later unregisters and closes.

```python
import socket
from zeroconf import ServiceInfo, Zeroconf

info = ServiceInfo(
    "_http._tcp.local.",
    "Demo Web Service._http._tcp.local.",
    addresses=[socket.inet_aton("127.0.0.1")],
    port=8080,
    properties={"path": "/"},
    server="demo-host.local.",
)
zc = Zeroconf()
zc.register_service(info)
# ... run ...
zc.unregister_service(info)
zc.close()
```

--------------------------------

### ServiceInfo constructor

Source: https://github.com/python-zeroconf/python-zeroconf

Creates a ServiceInfo object representing a single service instance. Use it to register a service or to hold resolved service details.

```APIDOC
## ServiceInfo constructor

### Description
Creates a ServiceInfo object representing a single service instance. Use it to register a service or to hold resolved service details.

### Method
Constructor

### Signature
```python
class ServiceInfo(RecordUpdateListener):
    def __init__(
        self,
        type_: str,
        name: str,
        port: int | None = None,
        weight: int = 0,
        priority: int = 0,
        properties: bytes | dict | None = None,
        server: str | None = None,
        host_ttl: int = _DNS_HOST_TTL,
        other_ttl: int = _DNS_OTHER_TTL,
        *,
        addresses: Sequence[bytes | str] | None = None,
        parsed_addresses: list[str] | None = None,
        interface_index: int | None = None,
    ) -> None:
```

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **type_** (str) - Required - Fully qualified service type, e.g. `"_http._tcp.local."`. Must match the type embedded in `name`.
- **name** (str) - Required - Fully qualified instance name, e.g. `"My Printer._http._tcp.local."`.
- **port** (int | None) - Optional - Service port. Default: `None`.
- **weight** (int) - Optional - SRV weight. Default: `0`.
- **priority** (int) - Optional - SRV priority. Default: `0`.
- **properties** (bytes | dict | None) - Optional - TXT payload: a dict of key/value pairs, or raw TXT bytes to reuse verbatim. Default: `None`.
- **server** (str | None) - Optional - Host server name; when `None` the instance name is used after registration (`set_server_if_missing`). Default: `None`.
- **host_ttl** (int) - Optional - TTL in seconds for host records (A/AAAA, SRV). Default: `_DNS_HOST_TTL` (120).
- **other_ttl** (int) - Optional - TTL in seconds for non-host records (PTR, TXT). Default: `_DNS_OTHER_TTL` (4500).
- **addresses** (Sequence[bytes | str] | None) - Optional (keyword-only) - IPv4/IPv6 addresses as packed bytes or strings. Default: `None`.
- **parsed_addresses** (list[str] | None) - Optional (keyword-only) - Alternative string-form addresses. Provided together with `addresses` it is an error. Default: `None`.
- **interface_index** (int | None) - Optional (keyword-only) - Interface index used to scope IPv6 link-local addresses. Default: `None`.

### Response
#### Success Response (200)
- **ServiceInfo** (ServiceInfo) - The constructed ServiceInfo object.

#### Error Response
- **TypeError** - `addresses` and `parsed_addresses` are both provided.
- **BadTypeInNameException** - The type embedded in `name` does not match `type_` (validated with `service_type_name`).
- **TypeError** - An address element is neither a valid IPv4/IPv6 string, bytes, nor integer.

### Request Example
```python
import socket
from zeroconf import ServiceInfo, Zeroconf

info = ServiceInfo(
    "_http._tcp.local.",
    "Demo Web Service._http._tcp.local.",
    addresses=[socket.inet_aton("127.0.0.1")],
    port=8080,
    properties={"path": "/", "version": "1.0"},
    server="demo-host.local.",
)
zc = Zeroconf()
zc.register_service(info)
```

### Response Example
None
```

--------------------------------

### Build a ServiceInfo for a service

Source: https://github.com/python-zeroconf/python-zeroconf

Create a ServiceInfo describing the service type, instance name, addresses, port, TXT properties, and server. The instance name must embed the type and match type_ or BadTypeInNameException is raised. Addresses can be packed bytes or strings via parsed_addresses; properties may be raw TXT bytes.

```python
import socket
from zeroconf import ServiceInfo

info = ServiceInfo(
    "_http._tcp.local.",                 # type_
    "Demo Web Service._http._tcp.local.", # instance name (must embed the type)
    addresses=[socket.inet_aton("192.168.1.10")],
    port=8080,
    properties={"path": "/", "version": "1.0"},
    server="demo-host.local.",
)
```

--------------------------------

### Register one IPv4 service with register_service/unregister_service

Source: https://github.com/python-zeroconf/python-zeroconf/blob/master/examples/registration.py

Canonical example in the repo: builds a ServiceInfo advertising a single IPv4 address (127.0.0.1) via multicast, constructs Zeroconf with a chosen IP version (set ip_version to IPVersion.V4Only for IPv4-only), then registers the service with register_service and unregisters/closes when interrupted. This is the only example in the repo that registers a single service and unregisters it.

```python
    service = ServiceInfo(
        "_http._tcp.local.",
        "Demo Web Service._http._tcp.local.",
        addresses=[socket.inet_aton("127.0.0.1")],
        port=8080,
        properties={"path": "/"},
        server="demo-host.local.",
    )

    zc = Zeroconf(ip_version=ip_version)
    print("registering Demo Web Service._http._tcp.local., press ctrl-c to exit")
    zc.register_service(service)
    try:
        while True:
            sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        print("unregistering")
        zc.unregister_service(service)
        zc.close()
```
