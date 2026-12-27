# vcrpy — use_cassette record_mode filter_headers http test

- Category: Profiling_Debug_Testing_Adv
- Library ID: /kevin1024/vcrpy
- Source: Context7 MCP

### Filter HTTP headers with filter_headers

Source: https://github.com/kevin1024/vcrpy/blob/master/docs/advanced.rst

Filters specified headers from recorded interactions. Use a list of header names to remove them from the cassette.

```python
with my_vcr.use_cassette('test.yml', filter_headers=['authorization']):
    # sensitive HTTP request goes here
```

--------------------------------

### Filter sensitive data from the request > Filter information from HTTP Headers

Source: https://github.com/kevin1024/vcrpy/blob/master/docs/advanced.rst

### Filter information from HTTP Headers

Use the `filter_headers` configuration option with a list of headers
to filter.

--------------------------------

### Advanced filter_headers usage with tuple values

Source: https://github.com/kevin1024/vcrpy/blob/master/docs/advanced.rst

Shows that passing a simple key string is equivalent to passing a (key, None) tuple. The tuple form allows replacing values or using callables.

```python
# original (still works)
vcr = VCR(filter_headers=['authorization'])

# new
vcr = VCR(filter_headers=[('authorization', None)])
```

--------------------------------

### Override options per cassette

Source: https://github.com/kevin1024/vcrpy/blob/master/docs/configuration.rst

Use vcr.use_cassette with per-cassette overrides for serializer and record_mode. These overrides take precedence over global config.

```python
with vcr.use_cassette('test.yml', serializer='json', record_mode='once'):
    # your http code here
```

--------------------------------

### Record and replay HTTP requests with vcr.use_cassette

Source: https://github.com/kevin1024/vcrpy/blob/master/docs/usage.rst

Use VCR.py as a context manager to record an HTTP request to a cassette file on first run and replay it on subsequent runs. The test becomes fast, deterministic, and accurate.

```python
import vcr
import urllib.request

with vcr.use_cassette('fixtures/vcr_cassettes/synopsis.yaml'):
    response = urllib.request.urlopen('http://www.iana.org/domains/reserved').read()
    assert b'Example domains' in response
```
