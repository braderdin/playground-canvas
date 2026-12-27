# weasyprint — HTML CSS write_pdf page size header footer print

- Category: Media_PDF_QR_Archives
- Library ID: /kozea/weasyprint
- Source: Context7 MCP

### Adjust page size and margins with CSS @page rule

Source: https://github.com/kozea/weasyprint/blob/main/docs/common_use_cases.rst

Use the CSS @page at-rule to change the page size and margins. This example changes the size to A3 landscape and sets a 3cm margin on each page.

```css
@page {
  size: A3 landscape; /* Change from the default size and orientation of A4 portrait */
  margin: 3cm; /* Set margin on each page */
}
```

--------------------------------

### Common Use Cases > Adjust Document Dimensions

Source: https://github.com/kozea/weasyprint/blob/main/docs/common_use_cases.rst

Adjust Document Dimensions
--------------------------

WeasyPrint does not provide support for adjusting page size or document margins
via command-line flags. This is best accomplished with the CSS ``@page``
at-rule, which can be added to the document or provided in a stylesheet.
Consider the following example:

.. code-block:: css

  @page {
    size: A3 landscape; /* Change from the default size and orientation of A4 portrait */
    margin: 3cm; /* Set margin on each page */
  }

To apply these rules from the command line without creating a separate CSS
file, use the ``-s`` option with shell process substitution:

.. code-block:: sh

  $ weasyprint input.html output.pdf -s <(echo "@page { size: A3 landscape; margin: 3cm }")

There is much more which can be achieved with the ``@page`` at-rule,
such as page numbers, headers, etc. Read more about the page_ at-rule.

--------------------------------

### CSS Paged Media Module Level 3

Source: https://github.com/kozea/weasyprint/blob/main/docs/api_reference.rst

The `CSS Paged Media Module Level 3`_ is a working draft including features for
paged media "describing how:

- page breaks are created and avoided;
- the page properties such as size, orientation, margins, border, and padding
  are specified;
- headers and footers are established within the page margins;
- content such as page counters are placed in the headers and footers; and
- orphans and widows can be controlled."

All the features of this draft are available, including:

- the ``@page`` rule and the ``:left``, ``:right``, ``:first`` and ``:blank``
  selectors;
- the page margin boxes;
- the page-based counters (with known limitations  `#93`_);
- the page ``size``, ``bleed`` and ``marks`` properties;
- the named pages.

--------------------------------

### CSS Named Strings for page headers

Source: https://github.com/kozea/weasyprint/blob/main/docs/api_reference.rst

Define a named string from an element's content and display it in a page margin box. Useful for adding chapter titles to page headers.

```css
@top-center { content: string(chapter) }
h2 { string-set: chapter "Current chapter: " content() }
```

--------------------------------

### Generate a local PDF with HTML(filename=...).write_pdf

Source: https://github.com/kozea/weasyprint/blob/main/weasyprint/__init__.py

The HTML class (constructed with a filename, e.g. HTML(filename='doc.html')) exposes write_pdf(), which renders the document and, when a target filename or file object is given, writes the PDF locally; without a target it returns PDF bytes. This is the public entry point for the user's request.

```python
    def write_pdf(self, target=None, zoom=1, finisher=None,
                  font_config=None, counter_style=None, color_profiles=None, **options):
        """Render the document to a PDF file.

        This is a shortcut for calling :meth:`render`, then
        :meth:`Document.write_pdf() <document.Document.write_pdf>`.

        :type target:
            :class:`str`, :class:`pathlib.Path` or :term:`file object`
        :param target:
            A filename where the PDF file is generated, a file object, or
            :obj:`None`.
        :param float zoom:
            The zoom factor in PDF units per CSS units.  **Warning**:
            All CSS units are affected, including physical units like
            ``cm`` and named sizes like ``A4``.  For values other than
            1, the physical CSS units will thus be "wrong".
        :type finisher: :term:`callable`
        :param finisher:
            A finisher function or callable that accepts the document and a
            :class:`pydyf.PDF` object as parameters. Can be passed to perform
            post-processing on the PDF right before the trailer is written.
        :type font_config: :class:`text.fonts.FontConfiguration`
        :param font_config:
            A font configuration handling ``@font-face`` rules.
        :type counter_style: :class:`css.counters.CounterStyle`
        :param counter_style:
            A dictionary storing ``@counter-style`` rules.
        :param options:
            The ``options`` parameter includes by default the
            :data:`DEFAULT_OPTIONS` values.
        :returns:
            The PDF as :obj:`bytes` if ``target`` is not provided or
            :obj:`None`, otherwise :obj:`None` (the PDF is written to
            ``target``).

        """
        new_options = DEFAULT_OPTIONS.copy()
        new_options.update(options)
        options = new_options
        document = self.render(
            font_config, counter_style, color_profiles, **options)
        # render() has already reported any unknown options; forward only the
        # known ones so they are not reported a second time by write_pdf().
        options = {key: options[key] for key in DEFAULT_OPTIONS}
        return document.write_pdf(target, zoom, finisher, **options)
```
