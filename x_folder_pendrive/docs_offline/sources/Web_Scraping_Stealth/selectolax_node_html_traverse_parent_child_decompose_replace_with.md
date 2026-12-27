# selectolax — node html traverse parent child decompose replace_with

- Category: Web_Scraping_Stealth
- Library ID: /websites/selectolax_readthedocs_io_en
- Source: Context7 MCP

### selectolax.lexbor module > replace_with

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

replace_with(_signatures_, _args_, _kwargs_, _defaults_, _fused_sigindex_={}_)¶

Replace current Node with specified value.

Parameters:

**value**str, bytes or Node

The text or Node instance to replace the Node with. When a text string is passed, it’s treated as text. All HTML tags will be escaped. Convert and pass the `Node` object when you want to work with HTML.

**move**bool, optional

When `True`, the `Node` object is moved instead of copied: it is removed from its current position and placed here. Defaults to `False`.

Examples

```
>>> tree = LexborHTMLParser('<div>Get <img src="" alt="Laptop"></div>')
>>> img = tree.css_first('img')
>>> img.replace_with(img.attributes.get('alt', ''))
>>> tree.body.child.html
'<div>Get Laptop</div>'
```

```
>>> html_parser = LexborHTMLParser('<div>Get <span alt="Laptop"><img src="/jpg"> <div></div></span></div>')
>>> html_parser2 = LexborHTMLParser('<div>Test</div>')
>>> img_node = html_parser.css_first('img')
>>> img_node.replace_with(html_parser2.body.child)
'<div>Get <span alt="Laptop"><div>Test</div> <div></div></span></div>'
```

--------------------------------

### replace_with with Node object

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Shows how to replace a node with another Node object. The example replaces an img tag with the body child of a second parser, moving the node (default move=False copies, but here it's used without move). The output shows the resulting HTML.

```python
>>> html_parser = LexborHTMLParser('<div>Get <span alt="Laptop"><img src="/jpg"> <div></div></span></div>')
>>> html_parser2 = LexborHTMLParser('<div>Test</div>')
>>> img_node = html_parser.css_first('img')
>>> img_node.replace_with(html_parser2.body.child)
'<div>Get <span alt="Laptop"><div>Test</div> <div></div></span></div>'
```

--------------------------------

### replace_with(value, move=False)

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Replaces the current node with the specified value. The value can be a string (treated as text) or a Node object.

```APIDOC
## replace_with(value, move=False)

### Description
Replaces the current node with the specified value. When a text string is passed, it's treated as text and HTML tags are escaped. Pass a Node object to work with HTML.

### Parameters
- **value** (str, bytes or Node) - The text or Node instance to replace the Node with.
- **move** (bool, optional) - When True, the Node object is moved instead of copied. Defaults to False.

### Example
```python
>>> tree = LexborHTMLParser('<div>Get <img src="" alt="Laptop"></div>')
>>> img = tree.css_first('img')
>>> img.replace_with(img.attributes.get('alt', ''))
>>> tree.body.child.html
'<div>Get Laptop</div>'
```
```

--------------------------------

### traverse(include_text=False, skip_empty=False)

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Performs a depth-first traversal starting at the current node. Optionally includes text nodes and skips empty ones.

```APIDOC
## traverse(include_text=False, skip_empty=False)

### Description
Performs a depth-first traversal starting at the current node. Optionally includes text nodes and skips empty ones.

### Parameters
- **include_text** (bool, optional) - When True, include text nodes in the traversal sequence. Defaults to False.
- **skip_empty** (bool, optional) - Skip text nodes that contain only ASCII whitespace when include_text is True. Defaults to False.

### Yields
- **LexborNode** - Nodes encountered in depth-first order beginning with the current node, filtered according to the provided options.

```

--------------------------------

### decompose(recursive=True)

Source: https://selectolax.readthedocs.io/en/latest/lexbor.html

Remove the current node from the tree.

```APIDOC
## decompose(recursive=True)

### Description
Remove the current node from the tree.

### Parameters
- **recursive** (bool) - Optional - Whenever to delete all its child nodes. Defaults to True.

### Examples
```
>>> tree = LexborHTMLParser(html)
>>> for tag in tree.css('script'):
>>>     tag.decompose()
```
```
