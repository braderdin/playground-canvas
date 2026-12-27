# python-docx — create read edit paragraphs tables docx

- Category: Documents_PDF_Office_Pandoc
- Library ID: /python-openxml/python-docx
- Source: Context7 MCP

### Reading paragraphs and tables from an existing document

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/document.py

The Document.paragraphs and Document.tables properties return the Paragraph and Table instances present in an opened docx file, in document order. These are the read-side entry points for extracting content from an existing document.

```python
    @property
    def paragraphs(self) -> List[Paragraph]:
        """The |Paragraph| instances in the document, in document order.

        Note that paragraphs within revision marks such as ``<w:ins>`` or ``<w:del>`` do
        not appear in this list.
        """
        return self._body.paragraphs

    # ...
    @property
    def tables(self) -> List[Table]:
        """All |Table| instances in the document, in document order.

        Note that only tables appearing at the top level of the document appear in this
        list; a table nested inside a table cell does not appear. A table within
        revision marks such as ``<w:ins>`` or ``<w:del>`` will also not appear in the
        list.
        """
        return self._body.tables
```

--------------------------------

### Edit runs/hyperlinks in place via Paragraph.iter_inner_content

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/text/paragraph.py

Directly answers editing existing paragraph/run text without replacing the whole paragraph: iterates the paragraph's inner content, yielding each Run and Hyperlink in document order so individual runs can be edited (e.g. via run.text, which preserves run formatting) while hyperlinks are kept intact, unlike paragraph.text assignment which replaces all content with a single run.

```python
    def iter_inner_content(self) -> Iterator[Run | Hyperlink]:
        """Generate the runs and hyperlinks in this paragraph, in the order they appear.

        The content in a paragraph consists of both runs and hyperlinks. This method
        allows accessing each of those separately, in document order, for when the
        precise position of the hyperlink within the paragraph text is important. Note
        that a hyperlink itself contains runs.
        """
        for r_or_hlink in self._p.inner_content_elements:
            yield (
                Run(r_or_hlink, self)
                if isinstance(r_or_hlink, CT_R)
                else Hyperlink(r_or_hlink, self)
            )
```

--------------------------------

### Create a Word document with python-docx

Source: https://github.com/python-openxml/python-docx/blob/master/docs/index.rst

This example creates a new document, adds a title, a paragraph with bold and italic runs, headings, a quote, bullet and numbered lists, a picture, a table, and a page break, then saves it as 'demo.docx'. It demonstrates the core API of python-docx.

```python
from docx import Document
from docx.shared import Inches

document = Document()

document.add_heading('Document Title', 0)

p = document.add_paragraph('A plain paragraph having some ')
p.add_run('bold').bold = True
p.add_run(' and some ')
p.add_run('italic.').italic = True

document.add_heading('Heading, level 1', level=1)
document.add_paragraph('Intense quote', style='Intense Quote')

document.add_paragraph(
    'first item in unordered list', style='List Bullet'
)
document.add_paragraph(
    'first item in ordered list', style='List Number'
)

document.add_picture('monty-truth.png', width=Inches(1.25))

records = (
    (3, '101', 'Spam'),
    (7, '422', 'Eggs'),
    (4, '631', 'Spam, spam, eggs, and spam')
)

table = document.add_table(rows=1, cols=3)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Qty'
hdr_cells[1].text = 'Id'
hdr_cells[2].text = 'Desc'
for qty, id, desc in records:
    row_cells = table.add_row().cells
    row_cells[0].text = str(qty)
    row_cells[1].text = id
    row_cells[2].text = desc

document.add_page_break()

document.save('demo.docx')
```

--------------------------------

### Append a run to a paragraph

Source: https://github.com/python-openxml/python-docx/blob/master/src/docx/text/paragraph.py

Paragraph.add_run() appends a new run containing `text` to the paragraph, leaving any existing runs (and the paragraph itself) untouched. This works on paragraph objects obtained from a table cell via cell.paragraphs, enabling adding runs inside table cells.

```python
    def add_run(self, text: str | None = None, style: str | CharacterStyle | None = None) -> Run:
        """Append run containing `text` and having character-style `style`.

        `text` can contain tab (``\\t``) characters, which are converted to the
        appropriate XML form for a tab. `text` can also include newline (``\\n``) or
        carriage return (``\\r``) characters, each of which is converted to a line
        break. When `text` is `None`, the new run is empty.
        """
        r = self._p.add_r()
        run = Run(r, self)
        if text:
            run.text = text
        if style:
            run.style = style
        return run
```

--------------------------------

### Create and read a Word document with python-docx

Source: https://github.com/python-openxml/python-docx/blob/master/README.md

Create a new Word document, add a paragraph, save it, then reopen the file and access the paragraph text. The output shows the Paragraph object and the retrieved text.

```python
>>> from docx import Document

>>> document = Document()
>>> document.add_paragraph("It was a dark and stormy night.")
<docx.text.paragraph.Paragraph object at 0x10f19e760>
>>> document.save("dark-and-stormy.docx")

>>> document = Document("dark-and-stormy.docx")
>>> document.paragraphs[0].text
'It was a dark and stormy night.'
```
