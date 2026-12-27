# beautifulsoup4 — soupstrainer lxml html.parser attrs string regex

- Category: Web_Scraping_Stealth
- Library ID: /websites/crummy_software_beautifulsoup_bs4_doc
- Source: Context7 MCP

### Create SoupStrainer objects for selective parsing

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

Define SoupStrainer instances to parse only specific tags, attributes, or short strings. The SoupStrainer constructor accepts the same arguments as searching methods: name, attrs, string, and **kwargs. Note that this feature does not work with the html5lib parser.

```python
from bs4 import SoupStrainer

only_a_tags = SoupStrainer("a")

only_tags_with_id_link2 = SoupStrainer(id="link2")

def is_short_string(string):
    return string is not None and len(string) < 10

only_short_strings = SoupStrainer(string=is_short_string)
```

--------------------------------

### bs4.filter module > SoupStrainer

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/api/bs4.html

The `ElementFilter` subclass used internally by Beautiful Soup.

A `SoupStrainer` encapsulates the logic necessary to perform the kind of matches supported by methods such as `Tag.find()`. `SoupStrainer` objects are primarily created internally, but you can create one yourself and pass it in as `parse_only` to the `BeautifulSoup` constructor, to parse a subset of a large document.

Internally, `SoupStrainer` objects work by converting the constructor arguments into `MatchRule` objects. Incoming tags/markup are matched against those rules.

Parameters:

- **name** -- One or more restrictions on the tags found in a document.

- **attrs** -- A dictionary that maps attribute names to restrictions on tags that use those attributes.

- **string** -- One or more restrictions on the strings found in a document.

- **kwargs** -- A dictionary that maps attribute names to restrictions on tags that use those attributes. These restrictions are additive to any specified in `attrs`.

--------------------------------

### Advanced parser customization > Parsing only part of a document

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

_class_ SoupStrainer¶

The `SoupStrainer` class takes the same arguments as a typical method from Searching the tree: name, attrs, string, and \*\*kwargs. Here are three `SoupStrainer` objects:

--------------------------------

### Módulo bs4.filter > SoupStrainer

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc.es/api/bs4.html

Parameters:

- **name** -- One or more restrictions on the tags found in a document.

- **attrs** -- A dictionary that maps attribute names to restrictions on tags that use those attributes.

- **string** -- One or more restrictions on the strings found in a document.

- **kwargs** -- A dictionary that maps attribute names to restrictions on tags that use those attributes. These restrictions are additive to any specified in `attrs`.

--------------------------------

### Parse document with SoupStrainer and show output

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

Uses the three SoupStrainer objects to parse the 'three sisters' HTML document with Python's built-in parser. The output shows only the matching elements: all <a> tags, the tag with id='link2', and short strings. The html5lib parser is not supported for this feature.

```python
html_doc = """<html><head><title>The Dormouse's story</title></head>
<body>
<p class="title"><b>The Dormouse's story</b></p>

<p class="story">Once upon a time there were three little sisters; and their names were
<a href="http://example.com/elsie" class="sister" id="link1">Elsie</a>,
<a href="http://example.com/lacie" class="sister" id="link2">Lacie</a> and
<a href="http://example.com/tillie" class="sister" id="link3">Tillie</a>;
and they lived at the bottom of a well.</p>

<p class="story">...</p>
"""

print(BeautifulSoup(html_doc, "html.parser", parse_only=only_a_tags).prettify())
# <a class="sister" href="http://example.com/elsie" id="link1">
#  Elsie
# </a>
# <a class="sister" href="http://example.com/lacie" id="link2">
#  Lacie
# </a>
# <a class="sister" href="http://example.com/tillie" id="link3">
#  Tillie
# </a>

print(BeautifulSoup(html_doc, "html.parser", parse_only=only_tags_with_id_link2).prettify())
# <a class="sister" href="http://example.com/lacie" id="link2">
#  Lacie
# </a>

print(BeautifulSoup(html_doc, "html.parser", parse_only=only_short_strings).prettify())
# Elsie
# ,
# Lacie
# and
# Tillie
# ...
#
```
