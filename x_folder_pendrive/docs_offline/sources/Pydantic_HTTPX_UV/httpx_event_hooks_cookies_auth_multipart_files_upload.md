# httpx — event hooks cookies auth multipart files upload

- Category: Pydantic_HTTPX_UV
- Library ID: /encode/httpx
- Source: Context7 MCP

### Upload files using multipart encoding with httpx.post

Source: https://github.com/encode/httpx/blob/master/docs/quickstart.md

Upload a file using HTTP multipart encoding by passing a dictionary mapping field names to opened binary file objects in the files parameter.

```pycon
>>> with open('report.xls', 'rb') as report_file:
...     files = {'upload-file': report_file}
...     r = httpx.post("https://httpbin.org/post", files=files)
>>> print(r.text)
{
  ...
  "files": {
    "upload-file": "<... binary content ...>"
  },
  ...
}
```

--------------------------------

### Event Hooks

Source: https://github.com/encode/httpx/blob/master/docs/advanced/event-hooks.md

Event hooks must always be set as a **list of callables**, and you may register
multiple event hooks for each type of event.

As well as being able to set event hooks on instantiating the client, there
is also an `.event_hooks` property, that allows you to inspect and modify
the installed hooks.

--------------------------------

### Include non-file form fields alongside file uploads

Source: https://github.com/encode/httpx/blob/master/docs/quickstart.md

Pass non-file data fields in a multipart upload request by supplying the data parameter along with the files parameter.

```pycon
>>> data = {'message': 'Hello, world!'}
>>> with open('report.xls', 'rb') as report_file:
...     files = {'file': report_file}
...     r = httpx.post("https://httpbin.org/post", data=data, files=files)
>>> print(r.text)
{
  ...
  "files": {
    "file": "<... binary content ...>"
  },
  "form": {
    "message": "Hello, world!",
  },
  ...
}
```

--------------------------------

### Explicitly set filename and content type for multipart upload

Source: https://github.com/encode/httpx/blob/master/docs/quickstart.md

Specify custom filenames and MIME types during file upload by providing a 3-item tuple containing the filename, file handle, and content type string.

```pycon
>>> with open('report.xls', 'rb') as report_file:
...     files = {'upload-file': ('report.xls', report_file, 'application/vnd.ms-excel')}
...     r = httpx.post("https://httpbin.org/post", files=files)
>>> print(r.text)
{
  ...
  "files": {
    "upload-file": "<... binary content ...>"
  },
  ...
}
```

--------------------------------

### Inspecting and updating event hooks via event_hooks property

Source: https://github.com/encode/httpx/blob/master/docs/advanced/event-hooks.md

Sets and updates lists of callable hooks directly on an existing client instance using the .event_hooks property.

```python
client = httpx.Client()
client.event_hooks['request'] = [log_request]
client.event_hooks['response'] = [log_response, raise_on_4xx_5xx]
```
