# beautifulsoup4 — find find_all css select get_text decompose

- Category: Web_Scraping_Stealth
- Library ID: /websites/crummy_software_beautifulsoup_bs4_doc
- Source: Context7 MCP

### select(selector, namespaces=None, limit=0, flags=0, **kwargs)

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc.es/api/bs4.html

Performs a CSS selection operation on the current element.Tag using the Soup Sieve library. Returns a ResultSet of matching tags.

```APIDOC
## select(selector, namespaces=None, limit=0, flags=0, **kwargs)

### Description
Performs a CSS selection operation on the current element.Tag using the Soup Sieve library. Returns a ResultSet of matching tags.

### Method
select

### Parameters
#### Path Parameters
- **selector** (str) - Required - A CSS selector.

#### Query Parameters
- **namespaces** (_NamespaceMapping | None) - Optional - A dictionary mapping namespace prefixes used in the CSS selector to namespace URIs. By default, Beautiful Soup will pass in the prefixes it encountered while parsing the document.
- **limit** (int) - Optional - After finding this number of results, stop looking.
- **flags** (int) - Optional - Flags to be passed into Soup Sieve's soupsieve.select() method.
- **kwargs** (Any) - Optional - Keyword arguments to be passed into Soup Sieve's soupsieve.select() method.

### Response
#### Success Response
Returns a ResultSet[element.Tag] containing the matching elements.
```

--------------------------------

### Select tags by ID using soup.css.select

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

Use CSS ID selectors with the .css property to find tags by their id attribute.

```python
soup.css.select("#link1")
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>]

soup.css.select("a#link2")
# [<a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>]
```

--------------------------------

### find_all()

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

The find_all() method looks through a tag's descendants and retrieves all descendants that match the given filters. It accepts various filter types including strings, regular expressions, lists, functions, and the value True.

```APIDOC
## find_all()

### Description
The `find_all()` method looks through a tag's descendants and retrieves _all_ descendants that match your filters. It accepts various filter types including strings, regular expressions, lists, functions, and the value True.

### Method
find_all

### Signature
find_all(name, attrs, recursive, string, limit, **kwargs)

### Parameters
#### name
- **name** (string, regular expression, list, function, or True) - Optional - Filter to only consider tags with certain names. Text strings are ignored.

#### attrs
- **attrs** (dictionary) - Optional - A dictionary of attribute filters. Useful for attributes that cannot be used as keyword arguments (e.g., data-* attributes or the 'name' attribute).

#### recursive
- **recursive** (boolean) - Optional - Whether to search all descendants or only direct children.

#### string
- **string** (string, regular expression, list, function, or True) - Optional - Filter to match against the text content of tags.

#### limit
- **limit** (integer) - Optional - Limit the number of results returned.

#### **kwargs
- **kwargs** (keyword arguments) - Optional - Any unrecognized keyword argument is turned into a filter that matches tags by their attributes. For example, `id='link2'` filters by the 'id' attribute.

### Response
Returns a list of all matching tags.

### Request Example
```python
soup.find_all("title")
# [<title>The Dormouse's story</title>]

soup.find_all("p", "title")
# [<p class="title"><b>The Dormouse's story</b></p>]

soup.find_all("a")
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>,
#  <a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>,
#  <a class="sister" href="http://example.com/tillie" id="link3">Tillie</a>]

soup.find_all(id="link2")
# [<a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>]

import re
soup.find(string=re.compile("sisters"))
# 'Once upon a time there were three little sisters; and their names were\n'
```

### Additional Examples
#### Filtering by attribute with regular expression
```python
soup.find_all(href=re.compile("elsie"))
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>]
```

#### Filtering by attribute existence
```python
soup.find_all(id=True)
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>,
#  <a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>,
#  <a class="sister" href="http://example.com/tillie" id="link3">Tillie</a>]
```

#### Using a custom function
```python
import re
def not_lacie(href):
    return href and not re.compile("lacie").search(href)

soup.find_all(href=not_lacie)
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>,
#  <a class="sister" href="http://example.com/tillie" id="link3">Tillie</a>]
```

#### Using a list of filters
```python
soup.find_all(id=["link1", re.compile("3$")])
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>,
#  <a class="sister" href="http://example.com/tillie" id="link3">Tillie</a>]
```

#### Filtering by multiple attributes
```python
soup.find_all(href=re.compile("elsie"), id='link1')
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>]
```

#### Using attrs for data-* attributes
```python
data_soup = BeautifulSoup('<div data-foo="value">foo!</div>', 'html.parser')
data_soup.find_all(attrs={"data-foo": "value"})
# [<div data-foo="value">foo!</div>]
```

#### Using attrs for the 'name' attribute
```python
name_soup = BeautifulSoup('<input name="email"/>', 'html.parser')
name_soup.find_all(name="email")
# []
name_soup.find_all(attrs={"name": "email"})
# [<input name="email"/>]
```
```

--------------------------------

### Contenido del módulo > select

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc.es/api/bs4.html

select(_select: str_, _namespaces: \_NamespaceMapping | None \= None_, _limit: int \= 0_, _flags: int \= 0_, _\*\*kwargs: Any_) → ResultSet\[element.Tag\]¶

Perform a CSS selection operation on the current `element.Tag`.

This uses the Soup Sieve library. For more information, see that library's documentation for the soupsieve.select() method.

Parameters:

- **selector** -- A CSS selector.

- **namespaces** -- A dictionary mapping namespace prefixes used in the CSS selector to namespace URIs. By default, Beautiful Soup will pass in the prefixes it encountered while parsing the document.

- **limit** -- After finding this number of results, stop looking.

- **flags** --

 Flags to be passed into Soup Sieve's soupsieve.select() method.

- **kwargs** --

 Keyword arguments to be passed into Soup Sieve's soupsieve.select() method.

--------------------------------

### Basic find_all() usage with various filters

Source: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

Shows common find_all() calls: by tag name, by tag with CSS class, by tag name 'a', by id attribute, and by string with regex. The last example requires importing re.

```python
soup.find_all("title")
# [<title>The Dormouse's story</title>]

soup.find_all("p", "title")
# [<p class="title"><b>The Dormouse's story</b></p>]

soup.find_all("a")
# [<a class="sister" href="http://example.com/elsie" id="link1">Elsie</a>,
#  <a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>,
#  <a class="sister" href="http://example.com/tillie" id="link3">Tillie</a>]

soup.find_all(id="link2")
# [<a class="sister" href="http://example.com/lacie" id="link2">Lacie</a>]

import re
soup.find(string=re.compile("sisters"))
# 'Once upon a time there were three little sisters; and their names were\n'
```
