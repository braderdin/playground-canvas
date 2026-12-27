# pypdf — metadata bookmarks annotations

- Category: Documents_PDF_Office_Pandoc
- Library ID: /py-pdf/pypdf
- Source: Context7 MCP

### outline

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfReader.rst

Read-only property for the outline present in the document (i.e., a collection of 'outline items' which are also known as 'bookmarks').

```APIDOC
## outline

### Description
Read-only property for the outline present in the document (i.e., a collection of 'outline items' which are also known as 'bookmarks').

### Property
outline

### Type
list[Destination | list[Destination | list[Destination]]]

### Access
Read-only
```

--------------------------------

### outline (property)

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

Read-only property for the outline present in the document (i.e., a collection of 'outline items' which are also known as 'bookmarks').

```APIDOC
## outline (property)

### Description
Read-only property for the outline present in the document (i.e., a collection of 'outline items' which are also known as 'bookmarks').

### Returns
- list[Destination | list[Destination | list[Destination]]]
```

--------------------------------

### Inspect outline, metadata and attachments of a PDF

Source: https://github.com/py-pdf/pypdf/blob/main/pypdf/_doc_common.py

Document-level read-only properties on the reader: `metadata` returns the document information dictionary, `outline` returns the outline/bookmark tree, and `attachments` maps attachment filenames to their lazily-decoded binary content (via EmbeddedFile). The `# ...` markers indicate omitted intervening lines in the same file.

```python
    @property
    def metadata(self) -> DocumentInformation | None:
        """
        Retrieve the PDF file's document information dictionary, if it exists.

        Note that some PDF files use metadata streams instead of document
        information dictionaries, and these metadata streams will not be
        accessed by this function.
        """
        retval = DocumentInformation()
        if self._info is None:
            return None
        retval.update(self._info)
        return retval

# ...

    @property
    def outline(self) -> OutlineType:
        """
        Read-only property for the outline present in the document
        (i.e., a collection of 'outline items' which are also known as
        'bookmarks').
        """
        return self._get_outline()

# ...

    @property
    def attachments(self) -> Mapping[str, list[bytes]]:
        """Mapping of attachment filenames to their content."""
        entries: dict[str, list[EmbeddedFile]] = {}

        for entry in self.attachment_list:
            for name in entry._names:
                entries.setdefault(name, []).append(entry)

        configuration = get_configuration()
        traversal_state = _TraversalState(entry_count=configuration.embedded_files_maximum_output_length)

        return LazyDict(
            {
                name: (self._get_attachment_contents, attachment_entries, traversal_state)
                for name, attachment_entries in entries.items()
            }
        )
```

--------------------------------

### metadata property

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfReader.rst

Retrieves the PDF file's document information dictionary, if it exists. Note that some PDF files use metadata streams instead of document information dictionaries, and these metadata streams will not be accessed by this function.

```APIDOC
## metadata property

### Description
Retrieve the PDF file’s document information dictionary, if it exists.

### Returns
- DocumentInformation | None
```

--------------------------------

### add_outline_item_dict(outline_item, parent, before, is_open)

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

Adds an outline item (bookmark) to the PDF using an OutlineItem or Destination object. Returns the added outline item as an indirect object.

```APIDOC
## add_outline_item_dict(outline_item, parent, before, is_open)

### Description
Adds an outline item (bookmark) to the PDF using an OutlineItem or Destination object. Returns the added outline item as an indirect object.

### Method
add_outline_item_dict

### Parameters
- **outline_item** (OutlineItem | Destination) - Required - The outline item or destination to add.
- **parent** (TreeObject | IndirectObject) - Optional - A reference to a parent outline item to create nested outline items.
- **before** (TreeObject | IndirectObject) - Optional - The outline item in front of which the new outline item is inserted. If None, the new outline item is appended.
- **is_open** (bool) - Optional - Whether the children of the outline item are shown. Defaults to True.

### Response
Returns the added outline item as an indirect object.
```
