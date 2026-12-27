# pypdfium2 — render pdf page to image pillow extract text

- Category: Documents_PDF_Office_Pandoc
- Library ID: /pypdfium2-team/pypdfium2
- Source: Context7 MCP

### Usage > Support model

Source: https://github.com/pypdfium2-team/pypdfium2/blob/main/docs/source/readme.md

Here are some examples of using the support model API.

* Import the library
  ```python
  import pypdfium2 as pdfium
  import pypdfium2.raw as pdfium_c
  ```
* Open a PDF using the helper class `PdfDocument` (supports file paths as string or `pathlib.Path`, or file content as bytes or byte stream)
  ```python
  pdf = pdfium.PdfDocument("./path/to/document.pdf")
  version = pdf.get_version()  # get the PDF standard version
  n_pages = len(pdf)  # get the number of pages in the document
  page = pdf[0]  # load a page
  ```
* Render the page
  ```python
  bitmap = page.render(
      scale = 1,    # 72dpi resolution
      rotation = 0, # no additional rotation
      # ... further rendering options
  )
  pil_image = bitmap.to_pil()
  pil_image.show()
  ```

  Note, with the PIL adapter, it might be advantageous to use `force_bitmap_format=pdfium_c.FPDFBitmap_BGRA, rev_byteorder=True` or perhaps `prefer_bgrx=True, maybe_alpha=True, rev_byteorder=True`, to achieve a pixel format supported natively by PIL, and avoid rendering with transparency to a non-alpha bitmap, which can slow down pdfium.

  With `.to_numpy()`, all formats are zero-copy, but passing either `maybe_alpha=True` (if dynamic pixel format is acceptable) or `force_bitmap_format=pdfium_c.FPDFBitmap_BGRA` is also recommended for the transparency problem.
* Try some page methods
  ```python
  # Get page dimensions in PDF canvas units (1pt->1/72in by default)
  width, height = page.get_size()
  # Set the absolute page rotation to 90° clockwise
  page.set_rotation(90)

  # Locate objects on the page
  for obj in page.get_objects():
      print(obj.level, obj.type, obj.get_bounds())
  ```
* Extract and search text
  ```python
  # Load a text page helper
  textpage = page.get_textpage()

  # Extract text from the whole page
  text_all = textpage.get_text_bounded()
  # Extract text from a specific rectangular area
  text_rect = textpage.get_text_bounded(left=50, bottom=100, right=width-50, top=height-100)
  # Extract text from a specific char range
  text_span = textpage.get_text_range(index=10, count=15)

  # Locate text on the page
  searcher = textpage.search("something", match_case=False, match_whole_word=False)
  # This returns the next occurrence as (char_index, char_count), or None if not found
  match = searcher.get_next()
  ```
* Read the table of contents
  ```python
  import pypdfium2.internal as pdfium_i

  for bm in pdf.get_toc(max_depth=15):
      count, dest = bm.get_count(), bm.get_dest()
      out = "    " * bm.level
      out += "[%s] %s -> " % (
          f"{count:+}" if count != 0 else "*",
          bm.get_title(),
      )
      if dest:
          index, (view_mode, view_pos) = dest.get_index(), dest.get_view()
          out += "%s  # %s %s" % (
              index+1 if index != None else "?",
              pdfium_i.ViewmodeToStr.get(view_mode),
              round(view_pos, 3),
          )
      else:
          out += "_"
      print(out)
  ```
* Create a new PDF with an empty A4 sized page
  ```python
  pdf = pdfium.PdfDocument.new()
  width, height = (595, 842)
  page_a = pdf.new_page(width, height)
  ```
* Include a JPEG image in a PDF
  ```python
  pdf = pdfium.PdfDocument.new()

  image = pdfium.PdfImage.new(pdf)
  image.load_jpeg("./tests/resources/mona_lisa.jpg")
  width, height = image.get_px_size()

  matrix = pdfium.PdfMatrix().scale(width, height)
  image.set_matrix(matrix)

  page = pdf.new_page(width, height)
  page.insert_obj(image)
  page.gen_content()
  ```
* Save the document
  ```python
  # PDF 1.7 standard
  pdf.save("output.pdf", version=17)
  ```

--------------------------------

### Text Page

Source: https://github.com/pypdfium2-team/pypdfium2/blob/main/docs/source/python_api.rst

#### get_text_bounded(left=None, bottom=None, right=None, top=None, errors='ignore')

Extract text from given boundaries, in PDF canvas units.
If a boundary value is None, it defaults to the corresponding value of [`PdfPage.get_bbox()`](#pypdfium2._helpers.page.PdfPage.get_bbox).

#### Versionchanged
Changed in version 5.7.1: The page bbox is now managed as a cached property, so it will only be retrieved if needed.
This helps avoid overhead when [`get_text_bounded()`](#pypdfium2._helpers.textpage.PdfTextPage.get_text_bounded) is called many times with given rectangles.
In the event that you changed the page bbox, manually `del textpage._page_bbox` (if loaded) or re-initialize the textpage.

* **Parameters:**
  **errors** (*str*) – Error treatment when decoding the data (see `codecs.decode()`).
* **Returns:**
  The text on the page area in question, or an empty string if no text was found.
* **Return type:**
  str

--------------------------------

### Render a page to PIL image

Source: https://github.com/pypdfium2-team/pypdfium2/blob/main/README.md

Render a page to a bitmap and convert to PIL image. Note: with the PIL adapter, consider using force_bitmap_format=pdfium_c.FPDFBitmap_BGRA, rev_byteorder=True or prefer_bgrx=True, maybe_alpha=True, rev_byteorder=True for native PIL pixel formats and to avoid slow transparency rendering.

```python
bitmap = page.render(
    scale = 1,    # 72dpi resolution
    rotation = 0, # no additional rotation
    # ... further rendering options
)
pil_image = bitmap.to_pil()
pil_image.show()
```

--------------------------------

### Usage > Support model

Source: https://github.com/pypdfium2-team/pypdfium2/blob/main/README.md

* Render the page
  ```python
  bitmap = page.render(
      scale = 1,    # 72dpi resolution
      rotation = 0, # no additional rotation
      # ... further rendering options
  )
  pil_image = bitmap.to_pil()
  pil_image.show()
  ```
  
  Note, with the PIL adapter, it might be advantageous to use `force_bitmap_format=pdfium_c.FPDFBitmap_BGRA, rev_byteorder=True` or perhaps `prefer_bgrx=True, maybe_alpha=True, rev_byteorder=True`, to achieve a pixel format supported natively by PIL, and avoid rendering with transparency to a non-alpha bitmap, which can slow down pdfium.
  
  With `.to_numpy()`, all formats are zero-copy, but passing either `maybe_alpha=True` (if dynamic pixel format is acceptable) or `force_bitmap_format=pdfium_c.FPDFBitmap_BGRA` is also recommended for the transparency problem.

--------------------------------

### get_text_bounded(left=None, bottom=None, right=None, top=None, errors='ignore')

Source: https://github.com/pypdfium2-team/pypdfium2/blob/main/docs/source/python_api.rst

Extracts text from given boundaries in PDF canvas units. If a boundary value is None, it defaults to the corresponding value of PdfPage.get_bbox().

```APIDOC
## get_text_bounded(left=None, bottom=None, right=None, top=None, errors='ignore')

### Description
Extract text from given boundaries, in PDF canvas units. If a boundary value is None, it defaults to the corresponding value of PdfPage.get_bbox().

### Parameters
- **errors** (str) - Error treatment when decoding the data (see codecs.decode()).

### Returns
- The text on the page area in question, or an empty string if no text was found.
- Return type: str
```
