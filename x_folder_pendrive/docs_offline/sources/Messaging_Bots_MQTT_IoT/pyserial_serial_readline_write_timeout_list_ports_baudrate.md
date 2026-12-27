# pyserial — Serial readline write timeout list_ports baudrate

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /pyserial/pyserial
- Source: Context7 MCP

### write_timeout

Source: https://github.com/pyserial/pyserial/blob/master/documentation/pyserial_api.rst

Property to get or set the write timeout.

```APIDOC
## write_timeout

### Description
Read or write current write timeout setting.

### Getter
Get current write timeout setting

### Setter
Set write timeout

### Type
float (seconds)

### Versionchanged
Changed in version 3.0: renamed from writeTimeout

```

--------------------------------

### serial.Serial.__init__

Source: https://github.com/pyserial/pyserial/blob/master/documentation/pyserial_api.rst

Constructor for the Serial class. Initializes a serial port with specified parameters and optionally opens it immediately if a port is given.

```APIDOC
## serial.Serial.__init__

### Description
Initializes a serial port object with the given parameters. If a port is specified, the port is opened immediately; otherwise, a subsequent call to open() is required.

### Method
Constructor

### Signature
Serial(port=None, baudrate=9600, bytesize=EIGHTBITS, parity=PARITY_NONE, stopbits=STOPBITS_ONE, timeout=None, xonxoff=False, rtscts=False, write_timeout=None, dsrdtr=False, inter_byte_timeout=None, exclusive=None)

### Parameters
- **port** (str or None) - Optional - Device name (e.g., '/dev/ttyUSB0' on Linux, 'COM3' on Windows). If None, port is not opened.
- **baudrate** (int) - Optional - Baud rate, e.g., 9600, 115200. Standard values: 50, 75, 110, 134, 150, 200, 300, 600, 1200, 1800, 2400, 4800, 9600, 19200, 38400, 57600, 115200. Higher values may work on many platforms.
- **bytesize** (int) - Optional - Number of data bits. Possible values: FIVEBITS, SIXBITS, SEVENBITS, EIGHTBITS.
- **parity** (int) - Optional - Parity checking. Possible values: PARITY_NONE, PARITY_EVEN, PARITY_ODD, PARITY_MARK, PARITY_SPACE.
- **stopbits** (int) - Optional - Number of stop bits. Possible values: STOPBITS_ONE, STOPBITS_ONE_POINT_FIVE, STOPBITS_TWO.
- **timeout** (float) - Optional - Read timeout in seconds. None waits forever, 0 is non-blocking, x sets timeout to x seconds.
- **xonxoff** (bool) - Optional - Enable software flow control.
- **rtscts** (bool) - Optional - Enable hardware (RTS/CTS) flow control.
- **write_timeout** (float) - Optional - Write timeout in seconds. If not set, write is blocking.
- **dsrdtr** (bool) - Optional - Enable hardware (DSR/DTR) flow control. Not supported on all platforms.
- **inter_byte_timeout** (float) - Optional - Inter-character timeout in seconds. None disables (default).
- **exclusive** (bool) - Optional - Set exclusive access mode (POSIX only). Port cannot be opened in exclusive mode if already open in exclusive mode.

### Exceptions
- **ValueError** - Raised when parameters are out of range (e.g., baud rate, data bits).
- **SerialException** - Raised when the device cannot be found or configured.

### Notes
- Enabling both xonxoff and rtscts together may not be supported.
- dsrdtr is silently ignored on some platforms. Setting it to None makes its state follow rtscts.
- Consider using serial_for_url() instead of creating Serial instances directly.
- Changed in version 2.5: dsrdtr defaults to False (instead of None).
- Changed in version 3.0: numbers as port argument are no longer supported.
- Added in version 3.3: exclusive flag.
```

--------------------------------

### baudrate

Source: https://github.com/pyserial/pyserial/blob/master/documentation/pyserial_api.rst

Property to get or set the baud rate.

```APIDOC
## baudrate

### Description
Read or write current baud rate setting.

### Getter
Get current baud rate

### Setter
Set new baud rate

### Type
int

```

--------------------------------

### serial.tools.list_ports.comports(include_links=False)

Source: https://github.com/pyserial/pyserial/blob/master/documentation/tools.rst

Returns a list of ListPortInfo objects representing available serial ports. Optionally includes symlinks under /dev on POSIX systems.

```APIDOC
## serial.tools.list_ports.comports(include_links=False)

### Description
Returns a list of ListPortInfo objects representing available serial ports. Optionally includes symlinks under /dev on POSIX systems.

### Parameters
- **include_links** (bool) - Optional - Include symlinks under /dev when they point to a serial port.

### Returns
A list containing ListPortInfo objects.

### Platform Support
- Posix (/dev files)
- Linux (/dev files, sysfs)
- OSX (iokit)
- Windows (setupapi, registry)

### Notes
- Items are returned in no particular order; sorting may be necessary.
- Reported strings vary across platforms and operating systems.
- On some systems, description and hardware ID may be None.
- On Linux, OSX, and Windows, extended USB information is available (VID:PID, SER, LOCATION) in the hwid string and as attributes.
- If include_links is true, devices under /dev are inspected for symlinks to known serial ports; these entries will include 'LINK' in their hwid string.
```

--------------------------------

### Short introduction > Readline

Source: https://github.com/pyserial/pyserial/blob/master/documentation/shortintro.rst

`readline()` reads up to one line, including the `\n` at the end.
Be careful when using `readline()`. Do specify a timeout when opening the
serial port otherwise it could block forever if no newline character is
received. If the `\n` is missing in the return value, it returned on timeout.

`readlines()` tries to read “all” lines which is not well defined for a
serial port that is still open. Therefore `readlines()` depends on having
a timeout on the port and interprets that as EOF (end of file). It raises an
exception if the port is not opened correctly. The returned list of lines do
not include the `\n`.

Both functions call `read()` to get their data and the serial port timeout
is acting on this function. Therefore the effective timeout, especially for
`readlines()`, can be much larger.

Do also have a look at the example files in the examples directory in the
source distribution or online.

#### NOTE
The `eol` parameter for `readline()` is no longer supported when
pySerial is run with newer Python versions (V2.6+) where the module
`io` is available.
