# xlsxwriter — worksheet format chart conditional_format autofilter

- Category: Excel_CSV_Data_Pipelines
- Library ID: /jmcnamara/xlsxwriter
- Source: Context7 MCP

### worksheet.autofilter()

Source: https://github.com/jmcnamara/xlsxwriter/blob/main/dev/docs/source/worksheet.rst

Sets the autofilter area in the worksheet. Allows users to filter data based on simple criteria.

```APIDOC
## worksheet.autofilter()

### Description
Set the autofilter area in the worksheet. An autofilter adds drop down lists to the headers of a 2D range of worksheet data, allowing users to filter data based on simple criteria.

### Method
N/A (SDK method)

### Endpoint
N/A (SDK method)

### Parameters
#### Parameters
- **first_row** (int) - Required - The first row of the range. (All zero indexed.)
- **first_col** (int) - Required - The first column of the range.
- **last_row** (int) - Required - The last row of the range.
- **last_col** (int) - Required - The last col of the range.

### Response
#### Success Response
- 0: Success.
- -1: Row or column is out of worksheet bounds.

### Request Example
```default
worksheet.autofilter('A1:D11')
```

```default
worksheet.autofilter(0, 0, 10, 3)
worksheet.autofilter('A1:D11')
```
```

--------------------------------

### conditional_format(first_row, first_col, last_row, last_col, options)

Source: https://github.com/jmcnamara/xlsxwriter/blob/main/dev/docs/source/worksheet.rst

Writes a conditional format to a range of cells. The method accepts either A1 or Row/Column notation and returns 0 on success, -1 if a row or column is out of worksheet bounds, or -2 for incorrect parameters or options.

```APIDOC
## conditional_format(first_row, first_col, last_row, last_col, options)

### Description
Writes a conditional format to a range of cells based on user defined criteria.

### Parameters
#### Path Parameters
- **first_row** (int) - Required - The first row of the range. (All zero indexed.)
- **first_col** (int) - Required - The first column of the range.
- **last_row** (int) - Required - The last row of the range.
- **last_col** (int) - Required - The last col of the range.
- **options** (dict) - Required - Conditional formatting options.

### Returns
- 0: Success.
- -1: Row or column is out of worksheet bounds.
- -2: Incorrect parameter or option.

### Request Example
```default
worksheet.conditional_format('B3:K12', {'type':     'cell',
                                        'criteria': '>=',
                                        'value':    50,
                                        'format':   format1})
```

```default
worksheet.conditional_format(0, 0, 2, 1, {'type':     'cell',
                                          'criteria': '>=',
                                          'value':    50,
                                          'format':   format1})

# This is equivalent to the following:
worksheet.conditional_format('A1:B3', {'type':     'cell',
                                        'criteria': '>=',
                                        'value':    50,
                                        'format':   format1})
```

```default
worksheet.conditional_format(0, 0, 4, 1, {...})
worksheet.conditional_format('B1',       {...})
worksheet.conditional_format('C1:E5',    {...})
```
```

--------------------------------

### Set autofilter range using row-column notation

Source: https://github.com/jmcnamara/xlsxwriter/blob/main/dev/docs/source/worksheet.rst

Equivalent to the A1 notation example; uses zero-indexed row and column numbers.

```default
worksheet.autofilter(0, 0, 10, 3)
```

```default
worksheet.autofilter('A1:D11')
```

--------------------------------

### worksheet.autofilter()

Source: https://github.com/jmcnamara/xlsxwriter/blob/main/dev/docs/source/worksheet.rst

Set the autofilter area in the worksheet.

* **Parameters:**
  * **first_row** (*int*) – The first row of the range. (All zero indexed.)
  * **first_col** (*int*) – The first column of the range.
  * **last_row** (*int*) – The last row of the range.
  * **last_col** (*int*) – The last col of the range.
* **Returns:**
  0: Success.
* **Returns:**
  -1: Row or column is out of worksheet bounds.

The `autofilter()` method allows an autofilter to be added to a worksheet. An
autofilter is a way of adding drop down lists to the headers of a 2D range of
worksheet data. This allows users to filter the data based on simple criteria
so that some data is shown and some is hidden.

![image](_images/autofilter3.png)

To add an autofilter to a worksheet:

```default
worksheet.autofilter('A1:D11')
```

Both row-column and A1 style notation are supported. The following are
equivalent:

```default
worksheet.autofilter(0, 0, 10, 3)
worksheet.autofilter('A1:D11')
```

See [Working with Cell Notation](working_with_cell_notation.md#cell-notation) for more details.

Filter conditions can be applied using the [`filter_column()`](#filter_column) or
[`filter_column_list()`](#filter_column_list) methods.

See [Working with Autofilters](working_with_autofilters.md#working-with-autofilters) for more details.

--------------------------------

### Working with Autofilters > Applying an autofilter

Source: https://github.com/jmcnamara/xlsxwriter/blob/main/dev/docs/source/working_with_autofilters.rst

The first step is to apply an autofilter to a cell range in a worksheet using
the [`autofilter()`](worksheet.md#autofilter) method:

```default
worksheet.autofilter('A1:D11')
```

As usual you can also use [Row-Column](working_with_cell_notation.md#cell-notation) notation:

```default
worksheet.autofilter(0, 0, 10, 3)  # Same as above.
```
