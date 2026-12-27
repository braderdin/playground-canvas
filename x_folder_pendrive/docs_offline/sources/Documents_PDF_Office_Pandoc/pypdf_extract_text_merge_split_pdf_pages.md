# pypdf — extract text merge split pdf pages

- Category: Documents_PDF_Office_Pandoc
- Library ID: /py-pdf/pypdf
- Source: Context7 MCP

### merge(position, fileobj, outline_item=None, pages=None, import_outline=True, excluded_fields=())

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

Merges pages from a given PDF file into the output file at a specified page number. Allows optional outline item, page range selection, outline import control, and exclusion of specific fields.

```APIDOC
## merge(position, fileobj, outline_item=None, pages=None, import_outline=True, excluded_fields=())

### Description
Merge the pages from the given file into the output file at the specified page number.

### Parameters
- **position** (int) - Required - The page number to insert this file. File will be inserted after the given number.
- **fileobj** (Path | str | IO[Any] | PdfReader) - Required - A File Object or an object that supports the standard read and seek methods similar to a File Object. Could also be a string representing a path to a PDF file.
- **outline_item** (str | None) - Optional - Optionally, you may specify a string to build an outline (aka 'bookmark') to identify the beginning of the included file.
- **pages** (str | PageRange | tuple[int, int] | tuple[int, int, int] | list[int] | list[PageObject] | None) - Optional - Can be a PageRange or a (start, stop[, step]) tuple or a list of pages to be processed to merge only the specified range of pages from the source document into the output document.
- **import_outline** (bool) - Optional - You may prevent the source document's outline (collection of outline items, previously referred to as 'bookmarks') from being imported by specifying this as False.
- **excluded_fields** (list[str] | tuple[str, ...] | None) - Optional - Provide the list of fields/keys to be ignored if /Annots is part of the list, the annotation will be ignored if /B is part of the list, the articles will be ignored.

### Raises
- **TypeError** - The pages attribute is not configured properly.
```

--------------------------------

### PdfWriter.add_page — the building block for splitting

Source: https://github.com/py-pdf/pypdf/blob/main/pypdf/_writer.py

add_page is the method used to split a PDF: it takes a page (usually acquired from a PdfReader instance) and appends it to the writer, returning the added PageObject. Multiple add_page calls on separate PdfWriter instances implement page-by-page splitting before writing each to bytes.

```python
    def add_page(
        self,
        page: PageObject,
        excluded_keys: Iterable[str] = (),
    ) -> PageObject:
        """
        Add a page to this PDF file.

        Recommended for advanced usage including the adequate excluded_keys.

        The page is usually acquired from a :class:`PdfReader<pypdf.PdfReader>`
        instance.

        Args:
            page: The page to add to the document. Should be
                an instance of :class:`PageObject<pypdf._page.PageObject>`
            excluded_keys:

        Returns:
            The added PageObject.

        """
        assert self.flattened_pages is not None, "mypy"
        return self._add_page(page, len(self.flattened_pages), excluded_keys)
```

--------------------------------

### merge

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

#### merge(position: int | None, fileobj: Path | str | IO[Any] | [PdfReader](PdfReader.md#pypdf.PdfReader), outline_item: str | None = None, pages: str | [PageRange](PageRange.md#pypdf.PageRange) | tuple[int, int] | tuple[int, int, int] | list[int] | list[[PageObject](PageObject.md#pypdf._page.PageObject)] | None = None, import_outline: bool = True, excluded_fields: list[str] | tuple[str, ...] | None = ()) → None

Merge the pages from the given file into the output file at the
specified page number.

* **Parameters:**
  * **position** – The *page number* to insert this file. File will
    be inserted after the given number.
  * **fileobj** – A File Object or an object that supports the standard
    read and seek methods similar to a File Object. Could also be a
    string representing a path to a PDF file.
  * **outline_item** – Optionally, you may specify a string to build an outline
    (aka ‘bookmark’) to identify the
    beginning of the included file.
  * **pages** – can be a [`PageRange`](PageRange.md#pypdf.PageRange)
    or a `(start, stop[, step])` tuple
    or a list of pages to be processed
    to merge only the specified range of pages from the source
    document into the output document.
  * **import_outline** – You may prevent the source document’s
    outline (collection of outline items, previously referred to as
    ‘bookmarks’) from being imported by specifying this as `False`.
  * **excluded_fields** – provide the list of fields/keys to be ignored
    if `/Annots` is part of the list, the annotation will be ignored
    if `/B` is part of the list, the articles will be ignored
* **Raises:**
  **TypeError** – The pages attribute is not configured properly

--------------------------------

### extract_text()

Source: https://github.com/py-pdf/pypdf/blob/main/docs/user/extract-text.md

Extracts text from a PDF page. This method parses the page's content stream and returns the text content.

```APIDOC
## extract_text()

### Description
Extracts text from a PDF page. This method parses the page's content stream and returns the text content.

### Method
`extract_text()`

### Parameters
#### Optional Parameters
- **visitor_text** (function) - Optional - A visitor function that is called for each text fragment. It receives five arguments: `text`, `user_matrix`, `tm_matrix`, `font_dictionary`, and `font_size`.
- **visitor_operand_before** (function) - Optional - A visitor function that is called before each operand. It receives four arguments: `operator`, `operand-arguments`, `current transformation matrix`, and `text matrix`.

### Return Value
- **str** - The extracted text from the page.

### Notes
- Extracting text requires parsing the whole content stream, which can be memory-intensive. Consider checking `len(page.get_contents().get_data())` beforehand to avoid OOM errors.
- If a page contains only an image (e.g., a scanned document), the extracted text may be minimal or empty. Consider using OCR software such as Tesseract OCR.

### Visitor Function Arguments
- `text`: The current text (as long as possible, can be up to a full line).
- `user_matrix`: Current matrix to move from user coordinate space (CTM).
- `tm_matrix`: Current matrix from text coordinate space.
- `font_dictionary`: Full font dictionary (may be `None` for unknown fonts).
- `font_size`: The size (in text coordinate space).

The matrix stores six parameters: the first four provide rotation/scaling, and the last two provide translation. It is recommended to use `user_matrix` as it takes into account all transformations.

To get the full transformation from text to user space, use the `mult()` function: `txt2user = mult(tm, cm)`. The font size is the raw text size and affected by `user_matrix`.

**Caveat**: In complicated documents, calculated positions may be difficult to determine.
```

--------------------------------

### extract_text

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PageObject.rst

Locate all text drawing commands, in the order they are provided in the content stream, and extract the text. This works well for some PDF files, but poorly for others, depending on the generator used. This will be refined in the future. Do not rely on the order of text coming out of this function, as it will change if this function is made more sophisticated. Arabic and Hebrew are extracted in the correct order. If required a custom RTL range of characters can be defined; see function set_custom_rtl. Additionally you can provide visitor methods to get informed on all operations and all text objects. For example in some PDF files this can be useful to parse tables.

```APIDOC
## extract_text

### Description
Locate all text drawing commands, in the order they are provided in the content stream, and extract the text.

This works well for some PDF files, but poorly for others, depending on the generator used. This will be refined in the future.

Do not rely on the order of text coming out of this function, as it will change if this function is made more sophisticated.

Arabic and Hebrew are extracted in the correct order. If required a custom RTL range of characters can be defined; see function set_custom_rtl.

Additionally you can provide visitor methods to get informed on all operations and all text objects. For example in some PDF files this can be useful to parse tables.

### Parameters
- **orientations** (int | tuple[int, ...]) - Optional - List of orientations extract_text will look for. Default = (0, 90, 180, 270). Note: currently only 0 (up), 90 (turned left), 180 (upside down), 270 (turned right). Silently ignored in “layout” mode.
- **space_width** (float | None) - Optional - Override default space width. Silently ignored in “layout” mode.
- **visitor_operand_before** (Callable[[Any, Any, Any, Any], None] | None) - Optional - Function to be called before processing an operation. It has four arguments: operator, operand-arguments, current transformation matrix and text matrix. Ignored with a warning in “layout” mode.
- **visitor_operand_after** (Callable[[Any, Any, Any, Any], None] | None) - Optional - Function to be called after processing an operation. It has four arguments: operator, operand-arguments, current transformation matrix and text matrix. Ignored with a warning in “layout” mode.
- **visitor_text** (Callable[[Any, Any, Any, Any, Any], None] | None) - Optional - Function to be called when extracting some text at some position. It has five arguments: text, current transformation matrix, text matrix, font-dictionary and font-size. The font-dictionary may be None in case of unknown fonts. If not None it may e.g. contain key “/BaseFont” with value “/Arial,Bold”. Ignored with a warning in “layout” mode.
- **extraction_mode** (Literal['plain', 'layout']) - Optional - “plain” for legacy functionality, “layout” for experimental layout mode functionality. NOTE: orientations, space_width, and visitor_* parameters are NOT respected in “layout” mode.
- **kwargs** - Optional - Additional keyword arguments:
  - **layout_mode_space_vertically** (bool) - Include blank lines inferred from y distance + font height. Defaults to True.
  - **layout_mode_scale_weight** (float) - Multiplier for string length when calculating weighted average character width. Defaults to 1.25.
  - **layout_mode_strip_rotated** (bool) - Layout mode does not support rotated text. Set to False to include rotated text anyway. If rotated text is discovered, layout will be degraded and a warning will result. Defaults to True.
  - **layout_mode_debug_path** (Path | None) - If supplied, must target a directory. Creates the following files with debug information for layout mode functions if supplied: fonts.json, tjs.json, bts.json, bt_groups.json.
  - **layout_mode_font_height_weight** (float) - Multiplier for font height when calculating blank lines. Defaults to 1.

### Returns
- **str** - The extracted text
```
