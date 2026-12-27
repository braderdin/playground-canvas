# flask — Blueprint app factory request jsonify errorhandler cli

- Category: FastAPI_Backend
- Library ID: /pallets/flask
- Source: Context7 MCP

### Define application-level 404 and 405 error handlers based on URL prefix

Source: https://github.com/pallets/flask/blob/main/docs/errorhandling.rst

Blueprint 404/405 handlers only fire from raise or abort inside the blueprint's views, not for invalid URLs. Define these handlers at the application level and branch on request.path to return different responses per URL prefix.

```python
from flask import jsonify, render_template

# at the application level
# not the blueprint level
@app.errorhandler(404)
def page_not_found(e):
    # if a request is in our blog URL space
    if request.path.startswith('/blog/'):
        # we return a custom blog 404 page
        return render_template("blog/404.html"), 404
    else:
        # otherwise we return our generic site-wide 404 page
        return render_template("404.html"), 404

@app.errorhandler(405)
def method_not_allowed(e):
    # if a request has the wrong method to our API
    if request.path.startswith('/api/'):
        # we return a json saying so
        return jsonify(message="Method Not Allowed"), 405
    else:
        # otherwise we return a generic site-wide 405 page
        return render_template("405.html"), 405
```

--------------------------------

### Return JSON error response for 404 using abort and jsonify

Source: https://github.com/pallets/flask/blob/main/docs/errorhandling.rst

Use abort(404, description=...) to trigger a JSON error handler that returns the description as the error message with status 404. The handler uses jsonify to format the response.

```python
from flask import abort, jsonify

@app.errorhandler(404)
def resource_not_found(e):
    return jsonify(error=str(e)), 404

@app.route("/cheese")
def get_one_cheese():
    resource = get_resource()

    if resource is None:
        abort(404, description="Resource not found")

    return jsonify(resource)
```

--------------------------------

### Register blueprint error handler with @errorhandler

Source: https://github.com/pallets/flask/blob/main/docs/blueprints.rst

Decorate a function on the blueprint to handle specific exceptions such as HTTP 404 errors raised from within blueprint views.

```python
@simple_page.errorhandler(404)
def page_not_found(e):
    return render_template('pages/404.html')
```

--------------------------------

### Blueprint Error Handlers

Source: https://github.com/pallets/flask/blob/main/docs/blueprints.rst

Blueprints support the `errorhandler` decorator just like the `Flask`
application object, so it is easy to make Blueprint-specific custom error
pages.

Here is an example for a “404 Page Not Found” exception:

Most error handlers will simply work as expected; however, there is a caveat
concerning handlers for 404 and 405 exceptions.  These error handlers are only
invoked from an appropriate `raise` statement or a call to `abort` in another
of the blueprint’s view functions; they are not invoked by, e.g., an invalid URL
access.  This is because the blueprint does not “own” a certain URL space, so
the application instance has no way of knowing which blueprint error handler it
should run if given an invalid URL.  If you would like to execute different
handling strategies for these errors based on URL prefixes, they may be defined
at the application level using the `request` proxy object:

See [Handling Application Errors](errorhandling.md).

--------------------------------

### Register Blueprint in create_app Application Factory

Source: https://github.com/pallets/flask/blob/main/docs/tutorial/views.rst

Registers the auth blueprint with app.register_blueprint() within the create_app factory function. Place this registration code at the end of the factory function before returning the application instance.

```python
def create_app():
    app = ...
    # existing code omitted

    from . import auth
    app.register_blueprint(auth.bp)

    return app
```
