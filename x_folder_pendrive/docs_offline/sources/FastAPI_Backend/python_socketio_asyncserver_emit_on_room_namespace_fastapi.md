# python-socketio — AsyncServer emit on room namespace fastapi

- Category: FastAPI_Backend
- Library ID: /miguelgrinberg/python-socketio
- Source: Context7 MCP

### Namespaces > Decorator-Based Namespaces

Source: https://github.com/miguelgrinberg/python-socketio/blob/main/docs/server.rst

Decorator-based namespaces are regular event handlers that include the `namespace` argument in their decorator:

```default
@sio.event(namespace='/chat')
def my_custom_event(sid, data):
    pass

@sio.on('my custom event', namespace='/chat')
def my_custom_event(sid, data):
    pass
```

When emitting an event, the `namespace` optional argument is used to specify which namespace to send it on. When the `namespace` argument is omitted, the default Socket.IO namespace, which is named `/`, is used.

It is important that applications that use multiple namespaces specify the correct namespace when setting up their event handlers and rooms using the optional `namespace` argument. This argument must also be specified when emitting events under a namespace. Most methods in the `socketio.Server` class have the optional `namespace` argument.

--------------------------------

### Namespaces > Class-Based Namespaces

Source: https://github.com/miguelgrinberg/python-socketio/blob/main/docs/server.rst

As an alternative to the decorator-based namespaces, the event handlers that belong to a namespace can be created as methods in a subclass of `socketio.Namespace`:

```default
class MyCustomNamespace(socketio.Namespace):
    def on_connect(self, sid, environ):
        pass

    def on_disconnect(self, sid, reason):
        pass

    def on_my_event(self, sid, data):
        self.emit('my_response', data)

sio.register_namespace(MyCustomNamespace('/test'))
```

For asyncio based servers, namespaces must inherit from `socketio.AsyncNamespace`, and can define event handlers as coroutines if desired:

```default
class MyCustomNamespace(socketio.AsyncNamespace):
    def on_connect(self, sid, environ):
        pass

    def on_disconnect(self, sid, reason):
        pass

    async def on_my_event(self, sid, data):
        await self.emit('my_response', data)

sio.register_namespace(MyCustomNamespace('/test'))
```

When class-based namespaces are used, any events received by the server are dispatched to a method named as the event name with the `on_` prefix. For example, event `my_event` will be handled by a method named `on_my_event`. If an event is received for which there is no corresponding method defined in the namespace class, then the event is ignored. All event names used in class-based namespaces must use characters that are legal in method names.

As a convenience to methods defined in a class-based namespace, the namespace instance includes versions of several of the methods in the `socketio.Server` and `socketio.AsyncServer` classes that default to the proper namespace when the `namespace` argument is not given.

In the case that an event has a handler in a class-based namespace, and also a decorator-based function handler, only the standalone function handler is invoked.

It is important to note that class-based namespaces are singletons. This means that a single instance of a namespace class is used for all clients, and consequently, a namespace instance cannot be used to store client specific information.

--------------------------------

### Rooms

Source: https://github.com/miguelgrinberg/python-socketio/blob/main/docs/server.rst

To make it easy for the server to emit events to groups of related clients,
the application can put its clients into “rooms”, and then address messages to
these rooms.

In previous examples, the `to` argument of the `socketio.SocketIO.emit()`
method was used to designate a specific client as the recipient of the event.
The `to` argument can also be given the name of a room, and then all the
clients that are in that room will receive the event.

The application can create as many rooms as needed and manage which clients are
in them using the `socketio.Server.enter_room()` and
`socketio.Server.leave_room()` methods. Clients can be in as many
rooms as needed and can be moved between rooms when necessary.

--------------------------------

### Class-based namespace with socketio.AsyncNamespace

Source: https://github.com/miguelgrinberg/python-socketio/blob/main/docs/server.rst

For asyncio-based servers, inherit from socketio.AsyncNamespace and define event handlers as coroutines if desired. The namespace instance provides versions of AsyncServer methods that default to the proper namespace.

```default
class MyCustomNamespace(socketio.AsyncNamespace):
    def on_connect(self, sid, environ):
        pass

    def on_disconnect(self, sid, reason):
        pass

    async def on_my_event(self, sid, data):
        await self.emit('my_response', data)

sio.register_namespace(MyCustomNamespace('/test'))
```

--------------------------------

### Emit event to a namespace

Source: https://github.com/miguelgrinberg/python-socketio/blob/main/docs/client.rst

Sends an event to the server on the '/chat' namespace by providing the namespace in the 'emit()' call.

```default
sio.emit('my message', {'foo': 'bar'}, namespace='/chat')
```
