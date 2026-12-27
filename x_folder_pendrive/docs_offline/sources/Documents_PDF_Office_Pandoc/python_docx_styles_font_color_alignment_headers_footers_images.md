# python-docx — styles font color alignment headers footers images

- Category: Documents_PDF_Office_Pandoc
- Library ID: /python-openxml/python-docx
- Source: Context7 MCP

### Set paragraph alignment using WD_ALIGN_PARAGRAPH

Source: https://github.com/python-openxml/python-docx/blob/master/docs/user/text.rst

Shows how to access the paragraph_format.alignment property and set it to WD_ALIGN_PARAGRAPH.CENTER. The initial value is None, indicating inheritance from the style hierarchy, and after assignment it returns CENTER (1).

```python
>>> from docx.enum.text import WD_ALIGN_PARAGRAPH
>>> document = Document()
>>> paragraph = document.add_paragraph()
>>> paragraph_format = paragraph.paragraph_format

>>> paragraph_format.alignment
None  # indicating alignment is inherited from the style hierarchy
>>> paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
>>> paragraph_format.alignment
CENTER (1)
```

--------------------------------

### Set font color and typeface name on a Font

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/text/font.py

Font.color returns a ColorFormat object (whose `.rgb` attribute sets the text color) and Font.name sets the typeface name for both ascii and hAnsi character sets. These are the properties you assign on a style's font (e.g. `styles['Heading 1'].font`).

```python
    @property
    def color(self):
        """A |ColorFormat| object providing a way to get and set the text color for this
        font."""
        return ColorFormat(self._element)

    # ...

    @property
    def name(self) -> str | None:
        """The typeface name for this |Font|.

        Causes the text it controls to appear in the named font, if a matching font is
        found. |None| indicates the typeface is inherited from the style hierarchy.
        """
        rPr = self._element.rPr
        if rPr is None:
            return None
        return rPr.rFonts_ascii

    @name.setter
    def name(self, value: str | None) -> None:
        rPr = self._element.get_or_add_rPr()
        rPr.rFonts_ascii = value
        rPr.rFonts_hAnsi = value
```

--------------------------------

### Access a heading style's Font to set font name and color

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/styles/style.py

Every style, including heading styles such as 'Heading 1', exposes its character formatting through the `.font` property, which returns a |Font| object. This is the entry point for setting font name and color on a heading style, e.g. `document.styles['Heading 1'].font.name = 'Arial'` and `document.styles['Heading 1'].font.color.rgb = RGBColor(0xFF, 0, 0)` (see the Font.color/Font.name snippet).

```python
    @property
    def font(self):
        """The |Font| object providing access to the character formatting properties for
        this style, such as font name and size."""
        return Font(self._element)
```

--------------------------------

### Access section footer and header

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/section.py

Section.footer returns the _Footer object representing the default page footer, and Section.header returns the _Header object for the default page header. Both are block-item containers, so footer paragraphs can be added or edited via `section.footer.paragraphs[0]` / `section.footer.add_paragraph(...)`, and header content (e.g. a picture added to `section.header.paragraphs[0]` via `run.add_picture`) uses `section.header`.

```python
    @lazyproperty
    def footer(self) -> _Footer:
        """|_Footer| object representing default page footer for this section.

        The default footer is used for odd-numbered pages when separate odd/even footers
        are enabled. It is used for both odd and even-numbered pages otherwise.
        """
        return _Footer(self._sectPr, self._document_part, WD_HEADER_FOOTER.PRIMARY)

    # ...

    @lazyproperty
    def header(self) -> _Header:
        """|_Header| object representing default page header for this section.

        The default header is used for odd-numbered pages when separate odd/even headers
        are enabled. It is used for both odd and even-numbered pages otherwise.
        """
        return _Header(self._sectPr, self._document_part, WD_HEADER_FOOTER.PRIMARY)
```

--------------------------------

### Paragraph alignment and spacing (ParagraphFormat)

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/text/parfmt.py

ParagraphFormat provides paragraph-level formatting: `alignment` sets justification via the WdParagraphAlignment enumeration; `line_spacing` sets spacing between baselines (float multiples of line height or a fixed Length); `space_before`/`space_after` set spacing before and after the paragraph. A value of None means the setting is inherited from the style hierarchy. This object is accessed via `paragraph.paragraph_format` and `paragraph_style.paragraph_format`, so it also covers formatting defined on paragraph styles.

```python
    @property
    def alignment(self):
        """A member of the :ref:`WdParagraphAlignment` enumeration specifying the
        justification setting for this paragraph.

        A value of |None| indicates paragraph alignment is inherited from the style
        hierarchy.
        """
        pPr = self._element.pPr
        if pPr is None:
            return None
        return pPr.jc_val

    @alignment.setter
    def alignment(self, value):
        pPr = self._element.get_or_add_pPr()
        pPr.jc_val = value

# ...

    @property
    def line_spacing(self):
        """|float| or |Length| value specifying the space between baselines in
        successive lines of the paragraph.

        A value of |None| indicates line spacing is inherited from the style hierarchy.
        A float value, e.g. ``2.0`` or ``1.75``, indicates spacing is applied in
        multiples of line heights. A |Length| value such as ``Pt(12)`` indicates spacing
        is a fixed height. The |Pt| value class is a convenient way to apply line
        spacing in units of points. Assigning |None| resets line spacing to inherit from
        the style hierarchy.
        """
        pPr = self._element.pPr
        if pPr is None:
            return None
        return self._line_spacing(pPr.spacing_line, pPr.spacing_lineRule)

    @line_spacing.setter
    def line_spacing(self, value):
        pPr = self._element.get_or_add_pPr()
        if value is None:
            pPr.spacing_line = None
            pPr.spacing_lineRule = None
        elif isinstance(value, Length):
            pPr.spacing_line = value
            if pPr.spacing_lineRule != WD_LINE_SPACING.AT_LEAST:
                pPr.spacing_lineRule = WD_LINE_SPACING.EXACTLY
        else:
            pPr.spacing_line = Emu(value * Twips(240))
            pPr.spacing_lineRule = WD_LINE_SPACING.MULTIPLE

# ...

    @property
    def space_after(self):
        """|Length| value specifying the spacing to appear between this paragraph and
        the subsequent paragraph.

        |None| indicates this value is inherited from the style hierarchy. |Length|
        objects provide convenience properties, such as :attr:`~.Length.pt` and
        :attr:`~.Length.inches`, that allow easy conversion to various length units.
        """
        pPr = self._element.pPr
        if pPr is None:
            return None
        return pPr.spacing_after

    @space_after.setter
    def space_after(self, value):
        self._element.get_or_add_pPr().spacing_after = value

    @property
    def space_before(self):
        """|Length| value specifying the spacing to appear between this paragraph and
        the prior paragraph.

        |None| indicates this value is inherited from the style hierarchy. |Length|
        objects provide convenience properties, such as :attr:`~.Length.pt` and
        :attr:`~.Length.cm`, that allow easy conversion to various length units.
        """
        pPr = self._element.pPr
        if pPr is None:
            return None
        return pPr.spacing_before

    @space_before.setter
    def space_before(self, value):
        self._element.get_or_add_pPr().spacing_before = value
```
