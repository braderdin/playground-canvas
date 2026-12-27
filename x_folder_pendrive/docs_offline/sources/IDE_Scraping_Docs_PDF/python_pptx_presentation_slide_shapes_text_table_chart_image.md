# python-pptx — Presentation slide shapes text table chart image

- Category: IDE_Scraping_Docs_PDF
- Library ID: /scanny/python-pptx
- Source: Context7 MCP

### Slide shape-tree API for text, groups, charts, tables, pictures and movies

Source: https://github.com/scanny/python-pptx/blob/master/src/pptx/shapes/shapetree.py

These methods on the slide's `.shapes` collection (SlideShapes / _BaseGroupShapes in src/pptx/shapes/shapetree.py) directly answer how to add editable text (add_textbox), grouped shapes (add_group_shape), charts (add_chart), native tables (add_table), pictures (add_picture) and a movie with an optional poster frame (add_movie's poster_frame_image argument) to a slide. The `add_movie` docstring notes a poster frame image is required for a movie and is displayed before the video starts; `add_group_shape` must be populated via its `.shapes` property and the returned table/chart graphic frames are accessed via their `.table`/`.chart` properties. Method bodies between signatures are omitted with `# ...`.

```python
    def add_chart(
        self,
        chart_type: XL_CHART_TYPE,
        x: Length,
        y: Length,
        cx: Length,
        cy: Length,
        chart_data: ChartData,
    ) -> Chart:
        """Add a new chart of `chart_type` to the slide.

        The chart is positioned at (`x`, `y`), has size (`cx`, `cy`), and depicts `chart_data`.
        `chart_type` is one of the :ref:`XlChartType` enumeration values. `chart_data` is a
        |ChartData| object populated with the categories and series values for the chart.

        Note that a |GraphicFrame| shape object is returned, not the |Chart| object contained in
        that graphic frame shape. The chart object may be accessed using the :attr:`chart`
        property of the returned |GraphicFrame| object.
        """
        # ...
    def add_group_shape(self, shapes: Iterable[BaseShape] = ()) -> GroupShape:
        """Return a |GroupShape| object newly appended to this shape tree.

        The group shape is empty and must be populated with shapes using methods on its shape
        tree, available on its `.shapes` property. The position and extents of the group shape are
        determined by the shapes it contains; its position and extents are recalculated each time
        a shape is added to it.
        """
        # ...
    def add_picture(
        self,
        image_file: str | IO[bytes],
        left: Length,
        top: Length,
        width: Length | None = None,
        height: Length | None = None,
    ) -> Picture:
        """Add picture shape displaying image in `image_file`.

        `image_file` can be either a path to a file (a string) or a file-like object. The picture
        is positioned with its top-left corner at (`top`, `left`). If `width` and `height` are
        both |None|, the native size of the image is used. If only one of `width` or `height` is
        used, the unspecified dimension is calculated to preserve the aspect ratio of the image.
        If both are specified, the picture is stretched to fit, without regard to its native
        aspect ratio.
        """
        # ...
    def add_textbox(self, left: Length, top: Length, width: Length, height: Length) -> Shape:
        """Return newly added text box shape appended to this shape tree.

        The text box is of the specified size, located at the specified position on the slide.
        """
        # ...
    def add_movie(
        self,
        movie_file: str | IO[bytes],
        left: Length,
        top: Length,
        width: Length,
        height: Length,
        poster_frame_image: str | IO[bytes] | None = None,
        mime_type: str = CT.VIDEO,
    ) -> GraphicFrame:
        """Return newly added movie shape displaying video in `movie_file`.

        **EXPERIMENTAL.** This method has important limitations:

        * The size must be specified; no auto-scaling such as that provided by :meth:`add_picture`
          is performed.
        * The MIME type of the video file should be specified, e.g. 'video/mp4'. The provided
          video file is not interrogated for its type. The MIME type `video/unknown` is used by
          default (and works fine in tests as of this writing).
        * A poster frame image must be provided, it cannot be automatically extracted from the
          video file. If no poster frame is provided, the default "media loudspeaker" image will
          be used.

        Return a newly added movie shape to the slide, positioned at (`left`, `top`), having size
        (`width`, `height`), and containing `movie_file`. Before the video is started,
        `poster_frame_image` is displayed as a placeholder for the video.
        """
        # ...
    def add_table(
        self, rows: int, cols: int, left: Length, top: Length, width: Length, height: Length
    ) -> GraphicFrame:
        """Add a |GraphicFrame| object containing a table.

        The table has the specified number of `rows` and `cols` and the specified position and
        size. `width` is evenly distributed between the columns of the new table. Likewise,
        `height` is evenly distributed between the rows. Note that the `.table` property on the
        returned |GraphicFrame| shape must be used to access the enclosed |Table| object.
        """
        # ...
```

--------------------------------

### Add chart or table and inspect GraphicFrame

Source: https://github.com/scanny/python-pptx/blob/master/docs/dev/analysis/shp-graphfrm.rst

Shows the python-pptx protocol for adding a chart or table to a slide. Both return a GraphicFrame object; use has_chart/has_table to distinguish and access the chart or table via the .chart or .table property.

```python
>>> shape = shapes.add_chart(style, type, x, y, cx, cy)
>>> type(shape)
<class 'pptx.shapes.graphfrm.GraphicFrame'>
>>> shape.has_chart
True
>>> shape.has_table
False
>>> shape.chart
<pptx.parts.chart.ChartPart object at 0x108c0e290>

>>> shape = shapes.add_table(rows=2, cols=2, x, y, cx, cy)
>>> type(shape)
<class 'pptx.shapes.graphfrm.GraphicFrame'>
>>> shape.has_chart
False
>>> shape.has_table
True
>>> shape.table
<pptx.shapes.table.Table object at 0x108c0e310>
```

--------------------------------

### Add a 3-by-3 table to a new presentation

Source: https://github.com/scanny/python-pptx/blob/master/docs/user/table.rst

Creates a new presentation with one slide and adds a 3-by-3 table at a specified position and size. The shape returned by add_table() contains the table; use shape.has_table to check and shape.table to access the table object.

```python
>>> from pptx import Presentation
>>> from pptx.util import Inches

>>> # ---create presentation with 1 slide---
>>> prs = Presentation()
>>> slide = prs.slides.add_slide(prs.slide_layouts[5])

>>> # ---add table to slide---
>>> x, y, cx, cy = Inches(2), Inches(2), Inches(4), Inches(1.5)
>>> shape = slide.shapes.add_table(3, 3, x, y, cx, cy)

>>> shape
<pptx.shapes.graphfrm.GraphicFrame object at 0x1022816d0>
>>> shape.has_table
True
>>> table = shape.table
>>> table
<pptx.table.Table object at 0x1096f8d90>
```

--------------------------------

### Add a table to a slide with python-pptx

Source: https://github.com/scanny/python-pptx/blob/master/docs/user/quickstart.rst

Creates a new presentation, adds a title-only slide, and inserts a 2x2 table at a specified position and size. Sets column widths, writes headings and body cells, then saves the presentation as 'test.pptx'.

```python
from pptx import Presentation
from pptx.util import Inches

prs = Presentation()
title_only_slide_layout = prs.slide_layouts[5]
slide = prs.slides.add_slide(title_only_slide_layout)
shapes = slide.shapes

shapes.title.text = 'Adding a Table'

rows = cols = 2
left = top = Inches(2.0)
width = Inches(6.0)
height = Inches(0.8)

table = shapes.add_table(rows, cols, left, top, width, height).table

# set column widths
table.columns[0].width = Inches(2.0)
table.columns[1].width = Inches(4.0)

# write column headings
table.cell(0, 0).text = 'Foo'
table.cell(0, 1).text = 'Bar'

# write body cells
table.cell(1, 0).text = 'Baz'
table.cell(1, 1).text = 'Qux'

prs.save('test.pptx')
```

--------------------------------

### Adding a table

Source: https://github.com/scanny/python-pptx/blob/master/docs/user/table.rst

The following code adds a 3-by-3 table in a new presentation:

```default
>>> from pptx import Presentation
>>> from pptx.util import Inches

>>> # ---create presentation with 1 slide---
>>> prs = Presentation()
>>> slide = prs.slides.add_slide(prs.slide_layouts[5])

>>> # ---add table to slide---
>>> x, y, cx, cy = Inches(2), Inches(2), Inches(4), Inches(1.5)
>>> shape = slide.shapes.add_table(3, 3, x, y, cx, cy)

>>> shape
<pptx.shapes.graphfrm.GraphicFrame object at 0x1022816d0>
>>> shape.has_table
True
>>> table = shape.table
>>> table
<pptx.table.Table object at 0x1096f8d90>
```

![image](_static/img/table-03.png)

A couple things to note:

* `SlideShapes.add_table()` returns a shape that contains the table, not
  the table itself. In PowerPoint, a table is contained in a graphic-frame
  shape, as is a chart or SmartArt. You can determine whether a shape
  contains a table using its `has_table` property and you
  access the table object using the shape’s `table`
  property.
