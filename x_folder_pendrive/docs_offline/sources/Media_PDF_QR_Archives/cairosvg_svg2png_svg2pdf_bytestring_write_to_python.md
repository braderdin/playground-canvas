# cairosvg — svg2png svg2pdf bytestring write_to python

- Category: Media_PDF_QR_Archives
- Library ID: /kozea/cairosvg
- Source: Context7 MCP

### svg2png byte-string input and output

Source: https://github.com/kozea/cairosvg/blob/main/cairosvg/surface.py

svg2png delegates to PNGSurface.convert, whose docstring specifies that the SVG source is passed as a ``bytestring`` (the only positional argument) and that the rendered PNG is returned as a byte string via ``output.getvalue()`` when ``write_to`` is None. This directly answers how svg2png consumes a bytestring and produces one back.

```python
        :param bytestring: The SVG source as a byte-string.
        :param file_obj: A file-like object.
        :param url: A filename, given as a string or a path-like object.
        # ...
        :param write_to: The filename of file-like object where to write the
                         output. If None or not provided, return a byte string.
        # ...
        tree = Tree(
            bytestring=bytestring, file_obj=file_obj, url=url, unsafe=unsafe,
            **kwargs)
        output = write_to or io.BytesIO()
        # ...
        instance.finish()
        if write_to is None:
            return output.getvalue()
```

--------------------------------

### SVG to PNG and SVG to PDF conversion functions

Source: https://github.com/kozea/cairosvg/blob/main/cairosvg/__init__.py

The public conversion API: svg2png() renders an SVG input to PNG via surface.PNGSurface.convert and svg2pdf() renders it to PDF via surface.PDFSurface.convert, directly answering the SVG to PDF and PNG conversion part of the question.

```python
def svg2png(bytestring=None, *, file_obj=None, url=None, dpi=96,
            parent_width=None, parent_height=None, scale=1, unsafe=False,
            background_color=None, negate_colors=False, invert_images=False,
            write_to=None, output_width=None, output_height=None):
    return surface.PNGSurface.convert(
        bytestring=bytestring, file_obj=file_obj, url=url, dpi=dpi,
        parent_width=parent_width, parent_height=parent_height, scale=scale,
        background_color=background_color, negate_colors=negate_colors,
        invert_images=invert_images, unsafe=unsafe, write_to=write_to,
        output_width=output_width, output_height=output_height)


def svg2pdf(bytestring=None, *, file_obj=None, url=None, dpi=96,
            parent_width=None, parent_height=None, scale=1, unsafe=False,
            background_color=None, negate_colors=False, invert_images=False,
            write_to=None, output_width=None, output_height=None):
    return surface.PDFSurface.convert(
        bytestring=bytestring, file_obj=file_obj, url=url, dpi=dpi,
        parent_width=parent_width, parent_height=parent_height, scale=scale,
        background_color=background_color, negate_colors=negate_colors,
        invert_images=invert_images, unsafe=unsafe, write_to=write_to,
        output_width=output_width, output_height=output_height)
```

--------------------------------

### Surface.convert classmethod (inherited by PNGSurface)

Source: https://github.com/kozea/cairosvg/blob/main/cairosvg/surface.py

This is the convert entry point inherited by PNGSurface. It accepts the SVG input as a byte-string, has unsafe=False by default for external resources, takes output_width/output_height to override the rendered dimensions, and passes remaining kwargs (such as url_fetcher) through to the Tree constructor.

```python
    @classmethod
    def convert(cls, bytestring=None, *, file_obj=None, url=None, dpi=96,
                parent_width=None, parent_height=None, scale=1, unsafe=False,
                background_color=None, negate_colors=False,
                invert_images=False, write_to=None, output_width=None,
                output_height=None, **kwargs):
        """Convert an SVG document to the format for this class.

        Specify the input by passing one of these:

        :param bytestring: The SVG source as a byte-string.
        :param file_obj: A file-like object.
        :param url: A filename, given as a string or a path-like object.

        Give some options:

        :param dpi: The ratio between 1 inch and 1 pixel.
        :param parent_width: The width of the parent container in pixels.
        :param parent_height: The height of the parent container in pixels.
        :param scale: The ouptut scaling factor.
        :param unsafe: A boolean allowing external file access, XML entities
                       and very large files
                       (WARNING: vulnerable to XXE attacks and various DoS).
                       This does NOT restrict fetching of the main SVG input
                       specified via the ``url`` parameter.
                       Applications should validate input URLs to prevent SSRF.


        Specifiy the output with:

        :param write_to: The filename of file-like object where to write the
                         output. If None or not provided, return a byte string.

        Only ``bytestring`` can be passed as a positional argument, other
        parameters are keyword-only.

        """
        tree = Tree(
            bytestring=bytestring, file_obj=file_obj, url=url, unsafe=unsafe,
            **kwargs)
        output = write_to or io.BytesIO()
        instance = cls(
            tree, output, dpi, None, parent_width, parent_height, scale,
            output_width, output_height, background_color,
            map_rgba=negate_color if negate_colors else None,
            map_image=invert_image if invert_images else None)
        instance.finish()
        if write_to is None:
            return output.getvalue()
```

--------------------------------

### Version 0.2, released on 2012-01-04

Source: https://github.com/kozea/cairosvg/blob/main/NEWS.rst

* **Change the Python API again** to be compatible with 0.1.1 and before:
  ``svg2pdf(source_as_bytes) -> bytes`` but still support filenames or
  file objects with keyword-only parameters. See the docstrings.
* Add support for ``display``, ``visibility``, ``stop-opacity`` and
  ``stroke-miterlimit``
* Internal refactoring

--------------------------------

### Version 0.1.2, released on 2011-12-14

Source: https://github.com/kozea/cairosvg/blob/main/NEWS.rst

**Backward incompatible change** in the Python API: previously the input
could be either a filename or SVG content as a string. Now a string is always
interpreted as a filename, but file-like objects are also accepted.
Use a StringIO object if you have SVG content in a string.
