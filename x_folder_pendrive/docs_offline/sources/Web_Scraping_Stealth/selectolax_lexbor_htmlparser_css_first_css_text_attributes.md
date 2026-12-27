# selectolax — lexbor htmlparser css_first css text attributes

- Category: Web_Scraping_Stealth
- Library ID: /websites/selectolax_readthedocs_io_en
- Source: Context7 MCP

### CSS attribute and pseudo-class selectors with LexborHTMLParser

Source: https://selectolax.readthedocs.io/en/latest/examples.html

Demonstrates various CSS selectors: class selectors, descendant selectors, pseudo-class `:first-child`, and attribute value selectors. The output shows counts and extracted text from matching elements.

```python
html = """
<div>
    <article class="post published" data-id="1">
        <h2>First Post</h2>
        <p>Content of first post</p>
        <div class="meta">
            <span class="author">John</span>
            <span class="date">2023-01-01</span>
        </div>
    </article>
    <article class="post draft" data-id="2">
        <h2>Second Post</h2>
        <p>Content of second post</p>
        <div class="meta">
            <span class="author">Jane</span>
            <span class="date">2023-01-02</span>
        </div>
    </article>
    <aside class="sidebar">
        <div class="widget">
            <h3>Popular Posts</h3>
            <ul>
                <li><a href="#1">First Post</a></li>
                <li><a href="#2">Second Post</a></li>
            </ul>
        </div>
    </aside>
</div>
"""

parser = LexborHTMLParser(html)

# Attribute selectors
published_posts = parser.css('article.post.published')
print(f"Published posts: {len(published_posts)}")

# Descendant selectors
authors = parser.css('article .meta .author')
for author in authors:
    print(f"Author: {author.text()}")

# Pseudo-class selectors
first_article = parser.css('article:first-child')
if first_article:
    print(f"First article title: {first_article[0].css_first('h2').text()}")

# Attribute value selectors
specific_post = parser.css_first('article[data-id="1"]')
if specific_post:
    print(f"Post ID 1 title: {specific_post.css_first('h2').text()}")
```

```text
Published posts: 1
Author: John
Author: Jane
First article title: First Post
Post ID 1 title: First Post
```

--------------------------------

### Select All Elements with CSS (p.p3)

Source: https://selectolax.readthedocs.io/en/latest/examples.html

Parses an HTML string with LexborHTMLParser and uses parser.css('p.p3') to iterate over all matching paragraph elements, printing node HTML, attributes, text, tag, parent tag, and last child. The output shows two matches, including a node with a boolean attribute 'vid' rendered as an empty string.

```python
from selectolax.lexbor import LexborHTMLParser

html = """
<body>
    <div id="text">
        <p class='p3' style='display:none;'>Excepteur <i>sint</i> occaecat cupidatat non proident</p>
        <p class='p3' vid>Lorem ipsum</p>
    </div>
    <div>
        <p id='stext'>Lorem ipsum dolor sit amet, ea quo modus meliore platonem.</p>
    </div>
</body>
"""

parser = LexborHTMLParser(html)
selector = "p.p3"

for node in parser.css(selector):
    print('---------------------')
    print('Node: %s' % node.html)
    print('attributes: %s' % node.attributes)
    print('node text: %s' % node.text(deep=True, separator='', strip=False))
    print('tag: %s' % node.tag)
    print('parent tag: %s' % node.parent.tag)
    if node.last_child:
        print('last child inside current node: %s' % node.last_child.html)
    print('---------------------\n')
```

```text
---------------------
Node: <p class='p3' style='display:none;'>Excepteur <i>sint</i> occaecat cupidatat non proident</p>
attributes: {'class': 'p3', 'style': 'display:none;'}
node text: Excepteur sint occaecat cupidatat non proident
tag: p
parent tag: div
last child inside current node: Excepteur <i>sint</i> occaecat cupidatat non proident
---------------------

---------------------
Node: <p class='p3' vid>Lorem ipsum</p>
attributes: {'class': 'p3', 'vid': ''}
node text: Lorem ipsum
tag: p
parent tag: div
last child inside current node: Lorem ipsum
---------------------
```

--------------------------------

### css_first(str query, default=None, strict=False)

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Same as css but returns only the first match. Optionally returns a default value if no match, and can enforce that there is strictly only one match.

```APIDOC
## css_first(str query, default=None, strict=False)

### Description
Same as css but returns only the first match.

### Parameters
- **query** (str) - Required - CSS selector.
- **default** (Any, default None) - Optional - Default value to return if there is no match.
- **strict** (bool, default False) - Optional - Set to True to check if there is strictly only one match in the document.

### Returns
- **selector** (LexborNode object) - The first matching node.
```

--------------------------------

### Using node.attrs to get and set attributes

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Shows how to access and modify node attributes via the attrs property. The example creates a LexborHTMLParser, selects a div, reads the id attribute, sets a new attribute, deletes an attribute, and then sets the id again. The final node.html output is '<div foo="bar" id="new_id"></div>'.

```python
>>> tree = LexborHTMLParser("<div id='a'></div>")
>>> node = tree.css_first('div')
>>> node.attrs
<div attributes, 1 items>
>>> node.attrs['id']
'a'
>>> node.attrs['foo'] = 'bar'
>>> del node.attrs['id']
>>> node.attributes
{'foo': 'bar'}
>>> node.attrs['id'] = 'new_id'
>>> node.html
'<div foo="bar" id="new_id"></div>'
```

--------------------------------

### selectolax.lexbor module

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

css\_first(_self_, _str query_, _default\=None_, _strict\=False_)¶

Same as css but returns only the first match.

Parameters:

**query**str

**default**Any, default None

Default value to return if there is no match.

**strict: bool, default False**

Set to True if you want to check if there is strictly only one match in the document.

Returns:

**selector**LexborNode object
