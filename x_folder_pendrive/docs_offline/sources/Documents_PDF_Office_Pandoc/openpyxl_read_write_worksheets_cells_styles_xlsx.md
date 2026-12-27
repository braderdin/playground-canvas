# openpyxl — read write worksheets cells styles xlsx

- Category: Documents_PDF_Office_Pandoc
- Library ID: /websites/openpyxl_readthedocs_io_en_stable
- Source: Context7 MCP

### Assigning and Reassigning Font Styles

Source: https://openpyxl.readthedocs.io/en/stable/styles.html

Cell styles are shared and immutable once assigned; attempting to modify a property like italic raises an error. To change a style, reassign it, which affects only the targeted cell.

```python
>>> from openpyxl.styles import colors
>>> from openpyxl.styles import Font, Color
>>> from openpyxl import Workbook
>>> wb = Workbook()
>>> ws = wb.active
>>>
>>> a1 = ws['A1']
>>> d4 = ws['D4']
>>> ft = Font(color="FF0000")
>>> a1.font = ft
>>> d4.font = ft
>>>
>>> a1.font.italic = True # is not allowed >>>
>>> # If you want to change the color of a Font, you need to reassign it::
>>>
>>> a1.font = Font(color="FF0000", italic=True) # the change only affects A1
```

--------------------------------

### Use WriteOnlyCell with styles and comments

Source: https://openpyxl.readthedocs.io/en/stable/optimized.html

Use this snippet when you need cells with styles or comments in a write-only workbook. It creates a WriteOnlyCell with a custom font and comment, then appends a row containing that cell, a float, and None. The workbook is saved once; saving again raises WorkbookAlreadySaved.

```Python
>>> from openpyxl import Workbook
>>> wb = Workbook(write_only = True)
>>> ws = wb.create_sheet()
>>> from openpyxl.cell import WriteOnlyCell
>>> from openpyxl.comments import Comment
>>> from openpyxl.styles import Font
>>> cell = WriteOnlyCell(ws, value="hello world")
>>> cell.font = Font(name='Courier', size=36)
>>> cell.comment = Comment(text="A comment", author="Author's Name")
>>> ws.append([cell, 3.14, None])
>>> wb.save('write_only_file.xlsx')
```

--------------------------------

### Apply styles to cells

Source: https://openpyxl.readthedocs.io/en/stable/styles.html

Shows how to set a font on a single cell using openpyxl. Styles are applied directly to cells.

```python
>>> from openpyxl.workbook import Workbook
>>> from openpyxl.styles import Font, Fill
>>> wb = Workbook()
>>> ws = wb.active
>>> c = ws['A1']
>>> c.font = Font(size=12)
```

--------------------------------

### Create a named style

Source: https://openpyxl.readthedocs.io/en/stable/styles.html

Creates a NamedStyle called 'highlight' with bold 20pt font and a thick black border. Named styles are mutable and can be applied to many cells at once.

```python
>>> from openpyxl.styles import NamedStyle, Font, Border, Side
>>> highlight = NamedStyle(name="highlight")
>>> highlight.font = Font(bold=True, size=20)
>>> bd = Side(style='thick', color="000000")
>>> highlight.border = Border(left=bd, top=bd, right=bd, bottom=bd)
```

--------------------------------

### Assign a named style to a cell (auto-registration)

Source: https://openpyxl.readthedocs.io/en/stable/styles.html

Assigning a named style to a cell automatically registers it with the workbook if not already registered.

```python
>>> ws['A1'].style = highlight
```
