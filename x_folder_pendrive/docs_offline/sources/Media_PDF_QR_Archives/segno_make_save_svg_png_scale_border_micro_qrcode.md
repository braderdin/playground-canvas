# segno — make save svg png scale border micro qrcode

- Category: Media_PDF_QR_Archives
- Library ID: /heuer/segno
- Source: Context7 MCP

### segno.QRCode.save

Source: https://github.com/heuer/segno/blob/master/docs/serializers.rst

Serializes a QR code or Micro QR code to a file in various formats. Supports parameters for border, scale, and colors.

```APIDOC
## segno.QRCode.save

### Description
Serializes a QR code or Micro QR code to a file in various formats. Supports parameters for border, scale, and colors.

### Method
save

### Parameters
#### Path Parameters
- **filename** (str) - Required - The output file path. The file extension determines the output format.

#### Query Parameters
- **border** (int or None) - Optional - The quiet zone size. If None, the default border size is used. Use 0 for no border.
- **scale** (int or float) - Optional - The scaling factor. Default is 1. Some serializers accept only integers, others accept floats.
- **dark** (str or None) - Optional - Color of dark modules. Accepts color names or hex codes. If None, the default dark color is used.
- **light** (str or None) - Optional - Color of light modules. Accepts color names or hex codes. If None, the default light color is used (or transparent for PNG).
- **unit** (str) - Optional - For SVG serializer, specifies the unit of the scale value (e.g., 'mm', 'cm').

### Request Example
```python
import segno
qrcode = segno.make('Tomorrow Never Knows')
qrcode.save('tomorrow-never-knows.svg')
```

### Response
#### Success Response (200)
- **file** (file) - The serialized QR code file is created at the specified path.

#### Response Example
No response body; the file is written to disk.

### Examples
```python
# Save with no border
qrcode.save('vampire-blues.svg', border=0)

# Save with larger border
qrcode.save('vampire-blues.png', border=10)

# Save with scale
qrcode.save('the-beatles.png', scale=10)

# Save with custom colors
qrcode.save('sgt-peppers.svg', dark='darkred', light='lightblue')

# Save with transparent background
qrcode.save('sgt-peppers.png', light=None)
```
```

--------------------------------

### Creating QR codes or Micro QR codes

Source: https://github.com/heuer/segno/blob/master/docs/make.rst

By default, the serialized (Micro) QR codes are black and white (or transparent)
and have a quiet zone (border) of four (or two for Micro QR Codes) light modules.
Nearly all output formats provide options to change at least the scale of the
code, the color of the dark modules, and the border, see
:py:func:`segno.QRCode.save()` and :doc:`serializers` for details.

.. code-block:: python

    >>> import segno
    >>> qrcode = segno.make('You Know My Name (Look Up The Number)')
    >>> qrcode.save('you-know-my-name-no-border.svg', border=0)  # no border / quiet zone
    >>> qrcode.save('you-know-my-name-color-green.svg',
    ...             dark='green')  # default border, dark modules are green
    >>> qrcode.save('you-know-my-name-background-grey.svg',
    ...             light='#eee')  # default border, background grey

--------------------------------

### Examples

Source: https://github.com/heuer/segno/blob/master/docs/man/segno.rst

Examples
--------

.. code-block:: bash

    $ segno "Up jumped the devil"

Prints a 2-Q QR code to the terminal


.. code-block:: bash

    $ segno --compact "I am the walrus"

Prints a 1-L QR code to the terminal in a more compact manner


.. code-block:: bash

    $ segno -o=yesterday.png "Yesterday"

Saves the 1-Q QR code as PNG image.


.. code-block:: bash

    $ segno -o=fool.svg --title="Example QR code" "The Fool on the Hill"

Saves the 2-Q QR code as SVG document with the given title.


.. code-block:: bash

    $ segno -o=a-day-in-the-life.svg --scale=10 --dark darkblue "A Day in the Life"

Saves the 1-L QR code as SVG document, using a scaling factor of 10 and the
dark modules use the color "darkblue" instead of black.


.. code-block:: bash

    $ segno -o rain.png -s 4 --dark "#003399" --micro RAIN


Saves the Micro QR Code (M2-M) as PNG image, using the color #003399 for dark
modules. Each module corresponds to 4 x 4 pixels because the scaling factor
was set to 4.

--------------------------------

### Save QR code with no border

Source: https://github.com/heuer/segno/blob/master/docs/serializers.rst

Uses the border parameter set to 0 to omit the quiet zone when saving an SVG.

```python
>>> import segno
>>> qrcode = segno.make('Vampire Blues')
>>> qrcode.save('vampire-blues.svg', border=0)  # No border
```

--------------------------------

### segno: Save Micro QR code PNG with custom color and scale

Source: https://github.com/heuer/segno/blob/master/docs/man/segno.rst

Saves a Micro QR code (M2-M) as a PNG image with dark modules colored #003399 and a scaling factor of 4 (each module is 4x4 pixels) using -s, --dark, and --micro.

```bash
$ segno -o rain.png -s 4 --dark "#003399" --micro RAIN
```
