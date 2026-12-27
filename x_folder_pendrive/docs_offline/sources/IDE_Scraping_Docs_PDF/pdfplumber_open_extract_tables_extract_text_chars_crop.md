# pdfplumber — open extract_tables extract_text chars crop

- Category: IDE_Scraping_Docs_PDF
- Library ID: /jsvine/pdfplumber
- Source: Context7 MCP

### .crop(bounding_box, relative=False, strict=True)

Source: https://github.com/jsvine/pdfplumber/blob/stable/README.md

Returns a version of the page cropped to the specified bounding box. The bounding box is expressed as a 4-tuple (x0, top, x1, bottom). Cropped pages retain objects that fall at least partly within the bounding box, and objects that fall only partly within are sliced to fit.

```APIDOC
## .crop(bounding_box, relative=False, strict=True)

### Description
Returns a version of the page cropped to the bounding box, expressed as a 4-tuple (x0, top, x1, bottom). Cropped pages retain objects that fall at least partly within the bounding box; objects that fall only partly within are sliced to fit. If relative=True, the bounding box is calculated as an offset from the top-left of the page's bounding box. When strict=True (default), the crop's bounding box must fall entirely within the page's bounding box.

### Method
crop

### Parameters
#### Path Parameters
- **bounding_box** (tuple) - Required - 4-tuple (x0, top, x1, bottom) specifying the crop region.
- **relative** (bool) - Optional - If True, the bounding box is relative to the page's top-left. Default: False.
- **strict** (bool) - Optional - If True, the bounding box must fall entirely within the page's bounding box. Default: True.

### Response
Returns a cropped Page object.
```

--------------------------------

### .extract_text(x_tolerance=3, x_tolerance_ratio=None, y_tolerance=3, layout=False, x_density=7.25, y_density=13, line_dir_render=None, char_dir_render=None, **kwargs)

Source: https://github.com/jsvine/pdfplumber/blob/stable/README.md

Collates all of the page's character objects into a single string. When layout=False, adds spaces and newlines based on character positions. When layout=True, attempts to mimic the structural layout of the text on the page(s).

```APIDOC
## .extract_text(x_tolerance=3, x_tolerance_ratio=None, y_tolerance=3, layout=False, x_density=7.25, y_density=13, line_dir_render=None, char_dir_render=None, **kwargs)

### Description
Collates all of the page's character objects into a single string. When `layout=False`, adds spaces where the difference between the `x1` of one character and the `x0` of the next is greater than `x_tolerance`, and newline characters where the difference between the `doctop` of one character and the `doctop` of the next is greater than `y_tolerance`. When `layout=True` (experimental), attempts to mimic the structural layout of the text on the page(s), using `x_density` and `y_density` to determine the minimum number of characters/newlines per "point."

### Parameters
- `x_tolerance` (number) - Optional - The horizontal tolerance for adding spaces when `layout=False`.
- `x_tolerance_ratio` (number) - Optional - If not `None`, uses a dynamic `x_tolerance` equal to `x_tolerance_ratio * previous_character["size"]`.
- `y_tolerance` (number) - Optional - The vertical tolerance for adding newlines when `layout=False`.
- `layout` (boolean) - Optional - If `True`, attempts to mimic the structural layout of the text.
- `x_density` (number) - Optional - Minimum number of characters per "point" when `layout=True`.
- `y_density` (number) - Optional - Minimum number of newlines per "point" when `layout=True`.
- `line_dir_render` (string) - Optional - Direction to render lines when `layout=True`; valid options: "ttb", "btt", "ltr", "rtl".
- `char_dir_render` (string) - Optional - Direction to render characters when `layout=True`; valid options: "ttb", "btt", "ltr", "rtl".
- `**kwargs` - Optional - Additional arguments passed to `.extract_words(...)` when `layout=True`.

### Returns
A string containing the extracted text.
```

--------------------------------

### extract_tables with table_settings

Source: https://github.com/jsvine/pdfplumber/blob/stable/README.md

The extract_tables method on a Page object accepts a table_settings argument to customize table extraction. The settings control line detection, snapping, joining, edge filtering, and text extraction.

```APIDOC
## [extract_tables] [Page.extract_tables]

### Description
Extracts tables from a PDF page using customizable settings. The method uses the page's vertical and horizontal lines (or rectangle edges) as cell-separators by default, but can be configured via the `table_settings` argument.

### Method
`extract_tables`

### Parameters
#### table_settings (dict) - Optional
- **vertical_strategy** (string) - Optional - Either `"lines"`, `"lines_strict"`, `"text"`, or `"explicit"`. Default: `"lines"`.
- **horizontal_strategy** (string) - Optional - Either `"lines"`, `"lines_strict"`, `"text"`, or `"explicit"`. Default: `"lines"`.
- **explicit_vertical_lines** (list) - Optional - A list of vertical lines that explicitly demarcate cells. Items can be numbers (x-coordinate) or line/rect/curve objects. Default: `[]`.
- **explicit_horizontal_lines** (list) - Optional - A list of horizontal lines that explicitly demarcate cells. Items can be numbers (y-coordinate) or line/rect/curve objects. Default: `[]`.
- **snap_tolerance** (number) - Optional - Parallel lines within this tolerance will be snapped to the same position. Default: `3`.
- **snap_x_tolerance** (number) - Optional - X-axis snap tolerance. Default: `3`.
- **snap_y_tolerance** (number) - Optional - Y-axis snap tolerance. Default: `3`.
- **join_tolerance** (number) - Optional - Line segments on the same infinite line with ends within this tolerance will be joined. Default: `3`.
- **join_x_tolerance** (number) - Optional - X-axis join tolerance. Default: `3`.
- **join_y_tolerance** (number) - Optional - Y-axis join tolerance. Default: `3`.
- **edge_min_length** (number) - Optional - Edges shorter than this will be discarded before reconstructing the table. Default: `3`.
- **edge_min_length_prefilter** (number) - Optional - Edges shorter than this will be discarded during initial edge filtering. Lowering can help capture small dashed lines. Default: `1`.
- **min_words_vertical** (integer) - Optional - When using `"vertical_strategy": "text"`, at least this many words must share the same alignment. Default: `3`.
- **min_words_horizontal** (integer) - Optional - When using `"horizontal_strategy": "text"`, at least this many words must share the same alignment. Default: `1`.
- **intersection_tolerance** (number) - Optional - Orthogonal edges must be within this tolerance to be considered intersecting. Default: `3`.
- **intersection_x_tolerance** (number) - Optional - X-axis intersection tolerance. Default: `3`.
- **intersection_y_tolerance** (number) - Optional - Y-axis intersection tolerance. Default: `3`.
- **text_tolerance** (number) - Optional - Tolerance for text extraction. Default: `3`.
- **text_x_tolerance** (number) - Optional - X-axis tolerance for text extraction and for word detection when using `text` strategy. Default: `3`.
- **text_y_tolerance** (number) - Optional - Y-axis tolerance for text extraction and for word detection when using `text` strategy. Default: `3`.
- **text_*** - Optional - All settings prefixed with `text_` are used when extracting text from each discovered table. All possible arguments to `Page.extract_text(...)` are also valid here.

### Response
Returns a list of extracted tables, each represented as a list of rows, each row being a list of cell texts.

### Request Example
```python
{
    "vertical_strategy": "lines", 
    "horizontal_strategy": "lines",
    "explicit_vertical_lines": [],
    "explicit_horizontal_lines": [],
    "snap_tolerance": 3,
    "snap_x_tolerance": 3,
    "snap_y_tolerance": 3,
    "join_tolerance": 3,
    "join_x_tolerance": 3,
    "join_y_tolerance": 3,
    "edge_min_length": 3,
    "edge_min_length_prefilter": 1,
    "min_words_vertical": 3,
    "min_words_horizontal": 1,
    "intersection_tolerance": 3,
    "intersection_x_tolerance": 3,
    "intersection_y_tolerance": 3,
    "text_tolerance": 3,
    "text_x_tolerance": 3,
    "text_y_tolerance": 3,
    "text_*": …
}
```
```

--------------------------------

### Python basic example: open PDF and print first character

Source: https://github.com/jsvine/pdfplumber/blob/stable/README.md

Opens a PDF with pdfplumber.open, accesses the first page, and prints the first character object.

```python
import pdfplumber

with pdfplumber.open("path/to/file.pdf") as pdf:
    first_page = pdf.pages[0]
    print(first_page.chars[0])
```

--------------------------------

### Extracting tables > Table-extraction methods

Source: https://github.com/jsvine/pdfplumber/blob/stable/README.md

`pdfplumber.Page` objects can call the following table methods:

| Method | Description |
|--------|-------------|
|`.find_tables(table_settings={})`|Returns a list of `Table` objects. The `Table` object provides access to the `.cells`, `.rows`, `.columns`, and `.bbox` properties, as well as the `.extract(x_tolerance=3, y_tolerance=3)` method.|
|`.find_table(table_settings={})`|Similar to `.find_tables(...)`, but returns the *largest* table on the page, as a `Table` object. If multiple tables have the same size — as measured by the number of cells — this method returns the table closest to the top of the page.|
|`.extract_tables(table_settings={})`|Returns the text extracted from *all* tables found on the page, represented as a list of lists of lists, with the structure `table -> row -> cell`.|
|`.extract_table(table_settings={})`|Returns the text extracted from the *largest* table on the page (see `.find_table(...)` above), represented as a list of lists, with the structure `row -> cell`.|
|`.debug_tablefinder(table_settings={})`|Returns an instance of the `TableFinder` class, with access to the `.edges`, `.intersections`, `.cells`, and `.tables` properties.|
