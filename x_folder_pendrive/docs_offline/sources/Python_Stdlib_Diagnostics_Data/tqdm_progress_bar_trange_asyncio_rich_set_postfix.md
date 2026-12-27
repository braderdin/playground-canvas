# tqdm — progress bar trange asyncio rich set_postfix

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /tqdm/tqdm
- Source: Context7 MCP

### tqdm.set_postfix(ordered_dict=None, refresh=True, **tqdm_kwargs)

Source: https://github.com/tqdm/tqdm/blob/master/README.rst

Sets or modifies the postfix (additional stats) with automatic formatting based on datatype. Optionally forces a refresh.

```APIDOC
## tqdm.set_postfix(ordered_dict=None, refresh=True, **tqdm_kwargs)

### Description
Set/modify postfix (additional stats) with automatic formatting based on datatype.

### Method
set_postfix

### Parameters
#### Parameters
- **ordered_dict** (dict or OrderedDict, optional) - Dictionary of postfix items.
- **refresh** (bool, optional) - Forces refresh [default: True].
- **kwargs** (dict, optional) - Additional keyword arguments.

### Response
None
```

--------------------------------

### tqdm API Reference > set_postfix

Source: https://github.com/tqdm/tqdm/blob/master/README.rst

def set_postfix(self, ordered_dict=None, refresh=True, **tqdm_kwargs):
    """
    Set/modify postfix (additional stats)
    with automatic formatting based on datatype.

    Parameters
    ----------
    ordered_dict  : dict or OrderedDict, optional
    refresh  : bool, optional
        Forces refresh [default: True].
    kwargs  : dict, optional
    """

--------------------------------

### tqdm.tqdm.set_postfix

Source: https://github.com/tqdm/tqdm/blob/master/README.rst

Set a postfix to be displayed on the right of the progress bar.

```APIDOC
## tqdm.tqdm.set_postfix

### Description
Set a postfix to be displayed on the right of the progress bar, formatted automatically based on argument's datatype.

### Method
`set_postfix(**kwargs)`

### Parameters
- `**kwargs` - Required - Key-value pairs to display

### Example
```python
from tqdm import tqdm, trange
from random import random, randint
from time import sleep

with trange(10) as t:
    for i in t:
        t.set_description('GEN %i' % i)
        t.set_postfix(loss=random(), gen=randint(1,999), str='h', lst=[1, 2])
        sleep(0.1)
```
```

--------------------------------

### Display dynamic description and postfix with trange

Source: https://github.com/tqdm/tqdm/blob/master/DEMO.ipynb

Shows how to use set_description and set_postfix to update custom information on a tqdm bar. The postfix is formatted automatically based on the argument's datatype. Also demonstrates using bar_format with postfix indexing and updating postfix values.

```python
from tqdm import tqdm, trange
from random import random, randint
from time import sleep

with trange(10) as t:
    for i in t:
        # Description will be displayed on the left
        t.set_description('GEN %i' % i)
        # Postfix will be displayed on the right,
        # formatted automatically based on argument's datatype
        t.set_postfix(loss=random(), gen=randint(1,999), str='h',
                      lst=[1, 2])
        sleep(0.1)

with tqdm(total=10, bar_format="{postfix[0]} {postfix[1][value]:>8.2g}",
          postfix=["Batch", dict(value=0)]) as t:
    for i in range(10):
        sleep(0.1)
        t.postfix[1]["value"] = i / 2
        t.update()
```

--------------------------------

### tqdm submodule class definitions

Source: https://github.com/tqdm/tqdm/blob/master/README.rst

Defines the tqdm classes for notebook, auto, asyncio, gui, tk, rich, and Keras/Dask callbacks. The asyncio version includes an as_completed classmethod wrapping asyncio.as_completed.

```python
class tqdm.notebook.tqdm(tqdm.tqdm):
    """IPython/Jupyter Notebook widget."""

class tqdm.auto.tqdm(tqdm.tqdm):
    """Automatically chooses between `tqdm.notebook` and `tqdm.tqdm`."""

class tqdm.asyncio.tqdm(tqdm.tqdm):
  """Asynchronous version."""
  @classmethod
  def as_completed(cls, fs, *, loop=None, timeout=None, total=None,
                   **tqdm_kwargs):
      """Wrapper for `asyncio.as_completed`."""

class tqdm.gui.tqdm(tqdm.tqdm):
    """Matplotlib GUI version."""

class tqdm.tk.tqdm(tqdm.tqdm):
    """Tkinter GUI version."""

class tqdm.rich.tqdm(tqdm.tqdm):
    """`rich.progress` version."""

class tqdm.keras.TqdmCallback(keras.callbacks.Callback):
    """Keras callback for epoch and batch progress."""

class tqdm.dask.TqdmCallback(dask.callbacks.Callback):
    """Dask callback for task progress."""
```
