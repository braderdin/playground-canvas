# python — xml.etree.ElementTree parse fromstring findall tostring

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### findall(match, namespaces=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/xml.etree.elementtree.rst

Finds all matching subelements, by tag name or path. Returns a list containing all matching elements in document order. namespaces is an optional mapping from namespace prefix to full name. Pass '' as prefix to move all unprefixed tag names in the expression into the given namespace.

```APIDOC
## findall(match, namespaces=None)

### Description
Finds all matching subelements, by tag name or path. Returns a list containing all matching elements in document order. *namespaces* is an optional mapping from namespace prefix to full name. Pass '' as prefix to move all unprefixed tag names in the expression into the given namespace.

### Method
findall

### Parameters
- **match** (string) - Required - Tag name or path.
- **namespaces** (dict) - Optional - Mapping from namespace prefix to full name.
```

--------------------------------

### xml.etree.ElementTree.fromstring

Source: https://github.com/python/cpython/blob/main/Doc/library/xml.etree.elementtree.rst

Parses an XML section from a string constant. Same as XML(). text is a string containing XML data. parser is an optional parser instance. If not given, the standard XMLParser parser is used. Returns an Element instance.

```APIDOC
## xml.etree.ElementTree.fromstring

### Description
Parses an XML section from a string constant. Same as XML(). text is a string containing XML data. parser is an optional parser instance. If not given, the standard XMLParser parser is used. Returns an Element instance.

### Method
Function

### Endpoint
xml.etree.ElementTree.fromstring

### Parameters
- **text** (str) - Required - A string containing XML data.
- **parser** (XMLParser) - Optional - An optional parser instance. If not given, the standard XMLParser parser is used.

### Response
Returns an Element instance.
```

--------------------------------

### xml.etree.ElementTree.parse(source, parser=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/xml.etree.elementtree.rst

Parses an XML section into an element tree. Returns an ElementTree instance.

```APIDOC
## xml.etree.ElementTree.parse(source, parser=None)

### Description
Parses an XML section into an element tree. *source* is a filename or file object containing XML data. *parser* is an optional parser instance. If not given, the standard `XMLParser` parser is used. Returns an `ElementTree` instance.

### Method
Function

### Parameters
- **source** (filename or file object) - Required - A filename or file object containing XML data.
- **parser** (XMLParser instance) - Optional - An optional parser instance. If not given, the standard `XMLParser` parser is used.

### Response
- **ElementTree** - An `ElementTree` instance.
```

--------------------------------

### ElementTree tostring, parse, and fromstring

Source: https://github.com/python/cpython/blob/main/Lib/xml/etree/ElementTree.py

Serializes an Element to a string (tostring), parses XML from a filename/file object into an ElementTree (parse), and parses an XML string constant into an Element via the fromstring alias for XML().

```python
def tostring(element, encoding=None, method=None, *,
             xml_declaration=None, default_namespace=None,
             short_empty_elements=True, standalone=None):
    """Generate string representation of XML element.

    All subelements are included.  If encoding is "unicode", a string
    is returned. Otherwise a bytestring is returned.

    *element* is an Element instance, *encoding* is an optional output
    encoding defaulting to US-ASCII, *method* is an optional output which
    can be one of "xml" (default), "html" or "text",
    *default_namespace* sets the default XML namespace (for "xmlns"),
    *standalone* is the value of the standalone document declaration
    in the XML declaration (omitted if None).

    Returns an (optionally) encoded string containing the XML data.

    """
    stream = io.StringIO() if encoding == 'unicode' else io.BytesIO()
    ElementTree(element).write(stream, encoding,
                               xml_declaration=xml_declaration,
                               default_namespace=default_namespace,
                               method=method,
                               short_empty_elements=short_empty_elements,
                               standalone=standalone)
    return stream.getvalue()

# ...

def parse(source, parser=None):
    """Parse XML document into element tree.

    *source* is a filename or file object containing XML data,
    *parser* is an optional parser instance defaulting to XMLParser.

    Return an ElementTree instance.

    """
    tree = ElementTree()
    tree.parse(source, parser)
    return tree

# ...

# Parse XML document from string constant.  Alias for XML().
fromstring = XML
```

--------------------------------

### Reference > Functions

Source: https://github.com/python/cpython/blob/main/Doc/library/xml.etree.elementtree.rst

### xml.etree.ElementTree.fromstring(text, parser=None)

Parses an XML section from a string constant.  Same as [`XML()`](#xml.etree.ElementTree.XML).  *text*
is a string containing XML data.  *parser* is an optional parser instance.
If not given, the standard [`XMLParser`](#xml.etree.ElementTree.XMLParser) parser is used.
Returns an [`Element`](#xml.etree.ElementTree.Element) instance.
