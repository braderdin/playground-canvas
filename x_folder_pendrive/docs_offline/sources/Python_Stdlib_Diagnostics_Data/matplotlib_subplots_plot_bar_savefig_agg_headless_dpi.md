# matplotlib — subplots plot bar savefig agg headless dpi

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /matplotlib/matplotlib
- Source: Context7 MCP

### Figure.savefig: fixed PNG dpi and PDF/PNG metadata parameters

Source: https://github.com/matplotlib/matplotlib/blob/main/lib/matplotlib/figure.py

Figure.savefig's signature and parameter documentation answering the savefig part of the query: dpi fixes the resolution in dots per inch (as used for raster output such as PNG), and metadata stores key/value pairs in image metadata, documented explicitly for 'png' with the Agg backend and for 'pdf' with the pdf backend.

```python
    def savefig(self, fname, *, transparent=None, **kwargs):
        """
        Save the current figure as an image or vector graphic to a file.

        Call signature::

          savefig(fname, *, transparent=None, dpi='figure', format=None,
                  metadata=None, bbox_inches=None, pad_inches=0.1,
                  facecolor='auto', edgecolor='auto', backend=None,
                  **kwargs
                 )

        The available output formats depend on the backend being used.
# ...
        dpi : float or 'figure', default: :rc:`savefig.dpi`
            The resolution in dots per inch.  If 'figure', use the figure's
            dpi value.

        format : str
            The file format, e.g. 'png', 'pdf', 'svg', ... The behavior when
            this is unset is documented under *fname*.

        metadata : dict, optional
            Key/value pairs to store in the image metadata. The supported keys
            and defaults depend on the image format and backend:

            - 'png' with Agg backend: See the parameter ``metadata`` of
              `~.FigureCanvasAgg.print_png`.
            - 'pdf' with pdf backend: See the parameter ``metadata`` of
              `~.backend_pdf.PdfPages`.
```

--------------------------------

### Headless Agg figure: line plot saved to PNG

Source: https://github.com/matplotlib/matplotlib/blob/main/galleries/examples/user_interfaces/canvasagg.py

Builds a matplotlib Figure directly on the Agg backend (no GUI, no pyplot), plots a line, and writes it to a PNG file with fig.savefig("test.png").

```python
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

fig = Figure(figsize=(5, 4), dpi=100)

# Do some plotting.
ax = fig.add_subplot()
ax.plot([1, 2, 3])

# Option 1: Save the figure to a file; can also be a file-like object (BytesIO,
# etc.).
fig.savefig("test.png")
```

--------------------------------

### Saving a figure with white background and resolution

Source: https://github.com/matplotlib/matplotlib/blob/main/galleries/tutorials/lifecycle.py

The lifecycle tutorial's 'Saving our plot' section shows how to save a figure with fig.savefig: transparent=False keeps the white (non-transparent) background, dpi controls output resolution, and bbox_inches='tight' trims padding. The saved format is chosen by the file extension (e.g. png or pdf); the line is commented out in the tutorial.

```python
# We can then use the :meth:`figure.Figure.savefig` in order to save the figure
# to disk. Note that there are several useful flags we show below:
#
# * ``transparent=True`` makes the background of the saved figure transparent
#   if the format supports it.
# * ``dpi=80`` controls the resolution (dots per square inch) of the output.
# * ``bbox_inches="tight"`` fits the bounds of the figure to our plot.

# Uncomment this line to save the figure.
# fig.savefig('sales.png', transparent=False, dpi=80, bbox_inches="tight")
```

--------------------------------

### Figure Introduction

Source: https://github.com/matplotlib/matplotlib/blob/main/galleries/users_explain/figure/figure_intro.rst

By default, the size of the saved Figure is set by the Figure size (in inches) and, for the raster
formats, the *dpi*.  If *dpi* is not set, then the *dpi* of the Figure is used.
Note that *dpi* still has meaning for vector formats like PDF if the Figure includes
Artists that have been :doc:`rasterized </gallery/misc/rasterization_demo>`; the
*dpi* specified will be the resolution of the rasterized objects.

--------------------------------

### Generate image without window using Figure instance

Source: https://github.com/matplotlib/matplotlib/blob/main/doc/users/faq.rst

Recommended since Matplotlib 3.1 for headless image generation. Explicitly creates a Figure instance, avoiding GUI framework interaction and window manager. Use savefig to write the image.

```python
from matplotlib.figure import Figure
fig = Figure()
ax = fig.subplots()
ax.plot([1, 2, 3])
fig.savefig('myfig.png')
```
