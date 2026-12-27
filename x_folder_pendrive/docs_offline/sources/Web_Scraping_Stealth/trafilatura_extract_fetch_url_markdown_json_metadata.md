# trafilatura — extract fetch_url markdown json metadata

- Category: Web_Scraping_Stealth
- Library ID: /adbar/trafilatura
- Source: Context7 MCP

### Customize extract output format (XML, JSON, Markdown)

Source: https://github.com/adbar/trafilatura/blob/master/docs/quickstart.rst

Shows how to change the output format of extract() to XML, JSON, or Markdown. JSON and Markdown examples also enable metadata extraction; JSON example discards comments.

```python
# change the output format to XML (allowing for preservation of document structure)
>>> result = extract(downloaded, output_format="xml")

# discard potential comments, extract metadata (off by default) and change the output to JSON
>>> extract(downloaded, output_format="json", with_metadata=True, include_comments=False)

# set the output to Markdown and extract metadata
>>> extract(downloaded, output_format="markdown", with_metadata=True)
```

--------------------------------

### extract()

Source: https://github.com/adbar/trafilatura/blob/master/docs/usage-python.rst

Extracts main content and metadata from downloaded HTML. Supports various output formats and options for including or excluding HTML elements.

```APIDOC
## extract()

### Description
Extracts main content and metadata from downloaded HTML. Supports various output formats and options for including or excluding HTML elements.

### Parameters
#### Query Parameters
- **downloaded** (string) - Required - The HTML content to extract from.
- **output_format** (string) - Optional - Output format: 'xml', 'json', 'txt', 'csv', 'markdown'.
- **with_metadata** (boolean) - Optional - Include metadata in output.
- **include_comments** (boolean) - Optional - Include comment sections (default: True).
- **include_tables** (boolean) - Optional - Extract text from HTML <table> elements (default: True).
- **include_formatting** (boolean) - Optional - Keep structural elements related to formatting.
- **include_links** (boolean) - Optional - Keep link targets.
- **include_images** (boolean) - Optional - Keep track of images.
- **url** (string) - Optional - URL of the page, used to convert relative links to absolute.

### Response
#### Success Response (200)
- **result** (string) - Extracted content in the specified format.

### Request Example
```python
# some formatting preserved in basic XML structure
>>> extract(downloaded, output_format="xml")

# output in JSON format with metadata extracted
>>> extract(downloaded, output_format="json", with_metadata=True)

# exclude comments from the output
>>> result = extract(downloaded, include_comments=False)

# skip tables and include links in the output
>>> result = extract(downloaded, include_tables=False, include_links=True)

# convert relative links to absolute links where possible
# (pass the same URL used to fetch "downloaded")
>>> extract(downloaded, output_format='xml', include_links=True, url="https://www.example.org")
```
```

--------------------------------

### Extract text from a webpage with fetch_url and extract

Source: https://github.com/adbar/trafilatura/blob/master/docs/faq.rst

Downloads a webpage with fetch_url() and extracts its main text with extract(). Returns a string or None if extraction fails. Add with_metadata=True for metadata or output_format="json" for structured results.

```python
from trafilatura import fetch_url, extract

downloaded = fetch_url('https://example.org')
result = extract(downloaded)
print(result)
```

--------------------------------

### Python extraction with fetch_url and extract

Source: https://github.com/adbar/trafilatura/blob/master/docs/index.rst

Shows the primary Python API: fetch a URL and extract main content as plain text or JSON with metadata. The output is truncated in the example.

```python
>>> from trafilatura import fetch_url, extract
>>> downloaded = fetch_url('https://github.blog/2019-03-29-leader-spotlight-erin-spiceland/')
>>> extract(downloaded)
'Erin Spiceland is a software engineer and ...'
>>> extract(downloaded, output_format="json", with_metadata=True)
'{"title": "Leader spotlight: Erin Spiceland", ...}'
```

--------------------------------

### Extract text and metadata from a URL with trafilatura

Source: https://github.com/adbar/trafilatura/blob/master/README.md

Fetches a URL and extracts the main text as a string, or as JSON with metadata when output_format='json' and with_metadata=True.

```python
>>> from trafilatura import fetch_url, extract
>>> downloaded = fetch_url("https://github.blog/2019-03-29-leader-spotlight-erin-spiceland/")
>>> extract(downloaded)
'Erin Spiceland is a software engineer and ...'
>>> extract(downloaded, output_format="json", with_metadata=True)
'{"title": "Leader spotlight: Erin Spiceland", "author": "Jessica Rudder", "text": "Erin Spiceland is a software engineer and ..."}'
```
