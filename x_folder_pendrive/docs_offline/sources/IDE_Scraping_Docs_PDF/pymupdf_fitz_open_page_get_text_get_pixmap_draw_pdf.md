# pymupdf — fitz open page get_text get_pixmap draw pdf

- Category: IDE_Scraping_Docs_PDF
- Library ID: /pymupdf/pymupdf
- Source: Context7 MCP

### get_pixmap

Source: https://github.com/pymupdf/pymupdf/blob/main/docs/classes/page/images.rst

Create a pixmap from the page. This is probably the most often used method to create a Pixmap. All parameters are keyword-only.

```APIDOC
## get_pixmap

### Description
Create a pixmap from the page. This is probably the most often used method to create a Pixmap. All parameters are keyword-only.

### Method
get_pixmap

### Parameters
- **matrix** (matrix_like) - Optional - default is Identity.
- **dpi** (int) - Optional - desired resolution in x and y direction. If not None, the "matrix" parameter is ignored.
- **colorspace** (str or Colorspace) - Optional - The desired colorspace, one of "GRAY", "RGB" or "CMYK" (case insensitive). Or specify a Colorspace, ie. one of the predefined ones: csGRAY, csRGB or csCMYK.
- **clip** (irect_like) - Optional - restrict rendering to the intersection of this area with the page's rectangle.
- **alpha** (bool) - Optional - whether to add an alpha channel. Always accept the default False if you do not really need transparency. This will save a lot of memory (25% in case of RGB … and pixmaps are typically large!), and also processing time. Also note an important difference in how the image will be rendered: with True the pixmap's samples area will be pre-cleared with 0x00. This results in transparent areas where the page is empty. With False the pixmap's samples will be pre-cleared with 0xff. This results in white where the page has nothing to show.
- **annots** (bool) - Optional - whether to also render annotations or to suppress them. You can create pixmaps for annotations separately.

### Returns
Pixmap of the page. For fine-controlling the generated image, the by far most important parameter is matrix. E.g. you can increase or decrease the image resolution by using Matrix(xzoom, yzoom). If zoom > 1, you will get a higher resolution: zoom=2 will double the number of pixels in that direction and thus generate a 2 times larger image. Non-positive values will flip horizontally, resp. vertically. Similarly, matrices also let you rotate or shear, and you can combine effects via e.g. matrix multiplication. See the Matrix section to learn more.

### Return type
Pixmap

### Note
- The pixmap will have "premultiplied" pixels if alpha=True. To learn about some background, e.g. look for "Premultiplied alpha" here.
- The method will respect any page rotation and will not exceed the intersection of clip and Page.cropbox. If you need the page's mediabox (and if this is a different rectangle), you can use a snippet like the following to achieve this:

```python
In [1]: import pymupdf
In [2]: doc=pymupdf.open("demo1.pdf")
In [3]: page=doc[0]
In [4]: rotation = page.rotation
In [5]: cropbox = page.cropbox
In [6]: page.set_cropbox(page.mediabox)
In [7]: page.set_rotation(0)
In [8]: pix = page.get_pixmap()
In [9]: page.set_cropbox(cropbox)
In [10]: if rotation != 0:
   ...:     page.set_rotation(rotation)
   ...:
In [11]:
```
```

--------------------------------

### Render page to image with get_pixmap and save

Source: https://github.com/pymupdf/pymupdf/blob/main/docs/faq/index.rst

Render a page to a pixmap using get_pixmap with a specified dpi (default 72) and save as PNG. Use a higher dpi for higher resolution. A Matrix can be used for more control over scaling and rotation.

```python
page = doc[0]
pix = page.get_pixmap(dpi=150)  # default is 72 dpi
pix.save("page.png")

# Higher resolution:
pix = page.get_pixmap(dpi=300)
```

--------------------------------

### Iterating pages, counting pages and rendering with a Matrix (examples/multiprocess-render.py)

Source: https://github.com/pymupdf/pymupdf/blob/main/docs/samples/multiprocess-render.py

Runnable example from the repo: opens a document, gets the page count with doc.page_count, iterates pages via doc[i] and renders each page with page.get_pixmap(alpha=False, matrix=mat), where mat is a pymupdf.Matrix (e.g. Matrix(0.2, 0.2) for 20% zoom). The commented line also shows where page.get_text(...) fits in the per-page loop.

```python
    doc = pymupdf.open(filename)  # open the document
    num_pages = doc.page_count  # get number of pages

    # pages per segment: make sure that cpu * seg_size >= num_pages!
    seg_size = int(num_pages / cpu + 1)
    seg_from = idx * seg_size  # our first page number
    seg_to = min(seg_from + seg_size, num_pages)  # last page number

    for i in range(seg_from, seg_to):  # work through our page segment
        page = doc[i]
        # page.get_text("rawdict")  # use any page-related type of work here, eg
        pix = page.get_pixmap(alpha=False, matrix=mat)
        # store away the result somewhere ...
        # pix.save("p-%i.png" % i)
```

--------------------------------

### Page drawing shape functions (draw_circle, draw_line, draw_oval, draw_rect, ...)

Source: https://github.com/pymupdf/pymupdf/blob/main/tests/test_drawings.py

From test_drawings2(): demonstrates the Page drawing shape functions - draw_circle, draw_line, draw_oval, draw_rect, draw_quad, draw_polyline, draw_bezier, draw_curve and draw_squiggle - drawing basic shapes one after the other on a new page.

```python
        r = pymupdf.Rect(100, 100, 200, 200)
        page.draw_circle(r.br, 2, color=0)
        r += delta

        page.draw_line(r.tl, r.br, color=0)
        r += delta

        page.draw_oval(r, color=0)
        r += delta

        page.draw_rect(r, color=0)
        r += delta

        page.draw_quad(r.quad, color=0)
        r += delta

        page.draw_polyline((r.tl, r.tr, r.br), color=0)
        r += delta

        page.draw_bezier(r.tl, r.tr, r.br, r.bl, color=0)
        r += delta

        page.draw_curve(r.tl, r.tr, r.br, color=0)
        r += delta

        page.draw_squiggle(r.tl, r.br, color=0)
        r += delta
```

--------------------------------

### Quick start > Render a page to an image

Source: https://github.com/pymupdf/pymupdf/blob/main/README.md

### Render a page to an image

```python
import pymupdf

doc = pymupdf.open("document.pdf")
page = doc[0]

pixmap = page.get_pixmap(dpi=150)
pixmap.save("page_0.png")
```
