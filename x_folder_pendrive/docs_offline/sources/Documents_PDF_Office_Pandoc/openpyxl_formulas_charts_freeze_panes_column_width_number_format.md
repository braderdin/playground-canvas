# openpyxl — formulas charts freeze panes column width number format

- Category: Documents_PDF_Office_Pandoc
- Library ID: /websites/openpyxl_readthedocs_io_en_stable
- Source: Context7 MCP

### Set number formats for cells

Source: https://openpyxl.readthedocs.io/en/stable/styles.html

Shows how to set number formats for cells, including automatic formatting for datetime values. The example sets a datetime in A1 and a number in A2 with a custom format '0.00'.

```python
>>> import datetime
>>> from openpyxl import Workbook
>>> wb = Workbook()
>>> ws = wb.active
>>> # set date using a Python datetime
>>> ws['A1'] = datetime.datetime(2010, 7, 21)
>>>
>>> ws['A1'].number_format
'yyyy-mm-dd h:mm:ss'
>>>
>>> ws["A2"] = 0.123456
>>> ws["A2"].number_format = "0.00" # Display to 2dp
```

--------------------------------

### freeze_panes setter implementation

Source: https://openpyxl.readthedocs.io/en/stable/_modules/openpyxl/worksheet/worksheet.html

Sets the freeze panes on a worksheet. Handles cell coordinates, converts 'A1' to None, and configures pane splits and selections for frozen rows/columns.

```python
    @freeze_panes.setter
    def freeze_panes(self, topLeftCell=None):
        if isinstance(topLeftCell, Cell):
            topLeftCell = topLeftCell.coordinate
        if topLeftCell == 'A1':
            topLeftCell = None

        if not topLeftCell:
            self.sheet_view.pane = None
            return

        row, column = coordinate_to_tuple(topLeftCell)

        view = self.sheet_view
        view.pane = Pane(topLeftCell=topLeftCell,
                        activePane="topRight",
                        state="frozen")
        view.selection[0].pane = "topRight"

        if column > 1:
            view.pane.xSplit = column - 1
        if row > 1:
            view.pane.ySplit = row - 1
            view.pane.activePane = 'bottomLeft'
            view.selection[0].pane = "bottomLeft"
            if column > 1:
                view.selection[0].pane = "bottomRight"
                view.pane.activePane = 'bottomRight'

        if row > 1 and column > 1:
            sel = list(view.selection)
            sel.insert(0, Selection(pane="topRight", activeCell=None, sqref=None))
            sel.insert(1, Selection(pane="bottomLeft", activeCell=None, sqref=None))
            view.selection = sel
```

--------------------------------

### Source code for openpyxl.worksheet.worksheet

Source: https://openpyxl.readthedocs.io/en/stable/_modules/openpyxl/worksheet/worksheet.html

    @freeze_panes.setter
    def freeze_panes(self, topLeftCell=None):
        if isinstance(topLeftCell, Cell):
            topLeftCell = topLeftCell.coordinate
        if topLeftCell == 'A1':
            topLeftCell = None

        if not topLeftCell:
            self.sheet_view.pane = None
            return

        row, column = coordinate_to_tuple(topLeftCell)

        view = self.sheet_view
        view.pane = Pane(topLeftCell=topLeftCell,
                        activePane="topRight",
                        state="frozen")
        view.selection[0].pane = "topRight"

        if column > 1:
            view.pane.xSplit = column - 1
        if row > 1:
            view.pane.ySplit = row - 1
            view.pane.activePane = 'bottomLeft'
            view.selection[0].pane = "bottomLeft"
            if column > 1:
                view.selection[0].pane = "bottomRight"
                view.pane.activePane = 'bottomRight'

        if row > 1 and column > 1:
            sel = list(view.selection)
            sel.insert(0, Selection(pane="topRight", activeCell=None, sqref=None))
            sel.insert(1, Selection(pane="bottomLeft", activeCell=None, sqref=None))
            view.selection = sel

--------------------------------

### ColumnDimension.__init__

Source: https://openpyxl.readthedocs.io/en/stable/_modules/openpyxl/worksheet/dimensions.html

Initializes a column dimension with width, visibility, and outline settings. Converts visible to hidden and auto_size to bestFit when provided.

```python
    def __init__(self,
                 worksheet,
                 index='A',
                 width=DEFAULT_COLUMN_WIDTH,
                 bestFit=False,
                 hidden=False,
                 outlineLevel=0,
                 outline_level=None,
                 collapsed=False,
                 style=None,
                 min=None,
                 max=None,
                 customWidth=False, # do not write
                 visible=None,
                 auto_size=None,):
        self.width = width
        self.min = min
        self.max = max
        if visible is not None:
            hidden = not visible
        if auto_size is not None:
            bestFit = auto_size
        self.bestFit = bestFit
        if outline_level is not None:
            outlineLevel = outline_level
        self.collapsed = collapsed
        super(ColumnDimension, self).__init__(index, hidden, outlineLevel,
                                              collapsed, worksheet, style=style)
```

--------------------------------

### class openpyxl.worksheet.views.Pane

Source: https://openpyxl.readthedocs.io/en/stable/api/openpyxl.worksheet.views.html

Represents a pane in a worksheet view. It defines the split or frozen panes with properties for position and state.

```APIDOC
## class openpyxl.worksheet.views.Pane

### Description
Represents a pane in a worksheet view. It defines the split or frozen panes with properties for position and state.

### Constructor Parameters
- **xSplit** (float) - Optional - Horizontal split position.
- **ySplit** (float) - Optional - Vertical split position.
- **topLeftCell** (str) - Optional - Top-left cell of the pane.
- **activePane** (str) - Optional - Must be one of {'bottomLeft', 'bottomRight', 'topLeft', 'topRight'}.
- **state** (str) - Optional - Must be one of {'split', 'frozen', 'frozenSplit'}.

### Attributes
- **activePane** (str) - Value must be one of {'bottomLeft', 'bottomRight', 'topLeft', 'topRight'}.
- **state** (str) - Value must be one of {'split', 'frozen', 'frozenSplit'}.
- **topLeftCell** (str) - Values must be of type <class 'str'>.
- **xSplit** (float) - Values must be of type <class 'float'>.
- **ySplit** (float) - Values must be of type <class 'float'>.
```
