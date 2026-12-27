# flask — blueprint request jsonify stream_with_context

- Category: FastAPI_Backend
- Library ID: /pallets/flask
- Source: Context7 MCP

### Wrap generator with stream_with_context() to access request data

Source: https://github.com/pallets/flask/blob/main/docs/patterns/streaming.rst

Keeps the request context active while the generator runs, preventing a RuntimeError when accessing proxies like request after the view returns.

```python
from flask import stream_with_context, request
from markupsafe import escape

@app.route('/stream')
def streamed_response():
    def generate():
        yield '<p>Hello '
        yield escape(request.args['name'])
        yield '!</p>'
    return stream_with_context(generate())
```

--------------------------------

### Streaming Contents > Streaming with Context

Source: https://github.com/pallets/flask/blob/main/docs/patterns/streaming.rst

The [`request`](../api.md#flask.request) proxy will not be active while the generator is
running, because the app has already returned control to the WSGI server at that
point. If you try to access `request`, you’ll get a `RuntimeError`.

If your generator function relies on data in `request`, use the
`stream_with_context()` wrapper. This will keep the request context active
during the generator.

--------------------------------

### Decorate generator function with @stream_with_context

Source: https://github.com/pallets/flask/blob/main/docs/patterns/streaming.rst

Applies stream_with_context directly as a decorator on the generator function to preserve the request context during streaming.

```python
@stream_with_context
def generate():
    ...

return generate()
```

--------------------------------

### Streaming Contents > Streaming with Context

Source: https://github.com/pallets/flask/blob/main/docs/patterns/streaming.rst

The `stream_template()` and
`stream_template_string()` functions automatically
use `stream_with_context()` if a request is active.

--------------------------------

### Return Serialized List Using jsonify

Source: https://github.com/pallets/flask/blob/main/docs/patterns/javascript.rst

Uses flask.jsonify to serialize other data structures such as lists into a JSON response object.

```python
from flask import jsonify

@app.route("/users")
def user_list():
    users = User.query.order_by(User.name).all()
    return jsonify([u.to_json() for u in users])
```
