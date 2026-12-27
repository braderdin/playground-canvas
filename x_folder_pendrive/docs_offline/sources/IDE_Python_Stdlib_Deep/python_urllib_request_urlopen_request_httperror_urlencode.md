# python — urllib.request urlopen Request HTTPError urlencode

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### Perform a POST request with urlopen and urlencode

Source: https://github.com/python/cpython/blob/main/Doc/library/urllib.request.rst

Use urllib.request.urlopen with the data parameter to send a POST request. The data must be a bytes object, so the urlencoded string is encoded to ASCII before being passed.

```python3
>>> import urllib.request
>>> import urllib.parse
>>> data = urllib.parse.urlencode({'spam': 1, 'eggs': 2, 'bacon': 0})
>>> data = data.encode('ascii')
>>> with urllib.request.urlopen("https://httpbin.org/post", data) as f:
...     print(f.read().decode('utf-8'))
...
```

--------------------------------

### Perform a GET request with urlopen and urlencode

Source: https://github.com/python/cpython/blob/main/Doc/library/urllib.request.rst

Use urllib.request.urlopen to fetch a URL with query parameters. The parameters are encoded with urllib.parse.urlencode and appended to the URL. The response is read and decoded as UTF-8.

```python3
>>> import urllib.request
>>> import urllib.parse
>>> params = urllib.parse.urlencode({'spam': 1, 'eggs': 2, 'bacon': 0})
>>> url = "https://www.python.org/?%s" % params
>>> with urllib.request.urlopen(url) as f:
...     print(f.read().decode('utf-8'))
...
```

--------------------------------

### HTTPError Example

Source: https://github.com/python/cpython/blob/main/Doc/howto/urllib2.rst

Demonstrates catching an HTTPError when urlopen receives an HTTP error response. The exception has a 'code' attribute and can be used as a response object with read, geturl, and info methods.

```APIDOC
## HTTPError

### Description
Every HTTP response from the server contains a numeric “status code”. Sometimes the status code indicates that the server is unable to fulfil the request. The default handlers will handle some of these responses for you (for example, if the response is a “redirection” that requests the client fetch the document from a different URL, urllib will handle that for you). For those it can’t handle, urlopen will raise an HTTPError. Typical errors include ‘404’ (page not found), ‘403’ (request forbidden), and ‘401’ (authentication required).

### Example
```python3
>>> req = urllib.request.Request('http://www.python.org/fish.html')
>>> try:
...     urllib.request.urlopen(req)
... except urllib.error.HTTPError as e:
...     print(e.code)
...     print(e.read())
...
404
b'<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
  "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">\n\n\n<html
  ...
  <title>Page Not Found</title>\n
  ...
```
```

--------------------------------

### Handle HTTPError and URLError separately with urlopen

Source: https://github.com/python/cpython/blob/main/Doc/howto/urllib2.rst

Use this approach when you want to distinguish between HTTP errors and URL errors. The except HTTPError clause must come before except URLError, otherwise URLError will also catch HTTPError.

```python
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
req = Request(someurl)
try:
    response = urlopen(req)
except HTTPError as e:
    print('The server couldn\'t fulfill the request.')
    print('Error code: ', e.code)
except URLError as e:
    print('We failed to reach a server.')
    print('Reason: ', e.reason)
else:
    # everything is fine
```

--------------------------------

### urllib.request.Request

Source: https://github.com/python/cpython/blob/main/Doc/library/urllib.request.rst

Represents an HTTP request. It allows specifying the URL, data, headers, and method. Used with urlopen() to send custom requests.

```APIDOC
## urllib.request.Request(url, data=None, headers={}, origin_req_host=None, unverifiable=False, method=None)

### Description
This class is an abstraction of a URL request.

### Method
Request()

### Parameters
- **url** (str) - The URL to request.
- **data** (bytes) - Optional. Data to send.
- **headers** (dict) - Optional. Headers to send.
- **origin_req_host** (str) - Optional. Original request host.
- **unverifiable** (bool) - Optional. Whether the request is unverifiable.
- **method** (str) - Optional. HTTP method.

### Response
Returns a Request object.

### Request Example
```python3
import urllib.request
DATA = b'some data'
req = urllib.request.Request(url='http://localhost:8080', data=DATA, method='PUT')
with urllib.request.urlopen(req) as f:
    pass
print(f.status)
print(f.reason)
```

### Response Example
```
200
OK
```
```
