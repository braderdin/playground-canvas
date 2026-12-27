# python — csv reader writer DictReader DictWriter dialect quoting

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### csv.reader(csvfile, *, dialect='excel', *, converter=None, **fmtparams)

Source: https://github.com/python/cpython/blob/main/Doc/library/csv.rst

Returns a reader object that processes lines from the given csvfile, which must be an iterable of strings. An optional dialect parameter defines the CSV dialect, and fmtparams keyword arguments can override individual formatting parameters. Each row is returned as a list of strings, with optional type conversion via the converter argument when QUOTE_NONNUMERIC is specified.

```APIDOC
## csv.reader(csvfile, *, dialect='excel', *, converter=None, **fmtparams)

### Description
Return a reader object that will process lines from the given *csvfile*. A csvfile must be an iterable of strings, each in the reader's defined csv format. A csvfile is most commonly a file-like object or list. If *csvfile* is a file object, it should be opened with `newline=''`. An optional *dialect* parameter can be given which is used to define a set of parameters specific to a particular CSV dialect. It may be an instance of a subclass of the `Dialect` class or one of the strings returned by the `list_dialects()` function. The other optional *fmtparams* keyword arguments can be given to override individual formatting parameters in the current dialect.

### Method
csv.reader

### Parameters
- **csvfile** (iterable of strings) - Required - An iterable of strings, most commonly a file-like object or list. If a file object, it should be opened with `newline=''`.
- **dialect** (str or Dialect subclass) - Optional - Defines a set of parameters specific to a particular CSV dialect. Defaults to 'excel'.
- **converter** (callable) - Optional - Called as `converter(index, field)` where *index* is the 0-based position of the field in the row. Used when `QUOTE_NONNUMERIC` is specified to transform unquoted fields.
- **fmtparams** - Optional - Keyword arguments to override individual formatting parameters in the current dialect.

### Response
Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the `QUOTE_NONNUMERIC` format option is specified, in which case unquoted fields are transformed with the optional *converter* argument, or into floats if it is not given.

### Request Example
```python3
>>> import csv
>>> with open('eggs.csv', newline='') as csvfile:
...     spamreader = csv.reader(csvfile, delimiter=' ', quotechar='|')
...     for row in spamreader:
...         print(', '.join(row))
Spam, Spam, Spam, Spam, Spam, Baked Beans
Spam, Lovely Spam, Wonderful Spam
```

where `eggs.csv` contains:

```text
Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|
```
```

--------------------------------

### csv.writer(csvfile, *, dialect='excel', *, formatter=None, **fmtparams)

Source: https://github.com/python/cpython/blob/main/Doc/library/csv.rst

Returns a writer object responsible for converting the user's data into delimited strings on the given file-like object. An optional dialect parameter defines the CSV dialect, and fmtparams keyword arguments can override individual formatting parameters. The value None is written as the empty string, and all other non-string data are stringified before being written with the optional formatter argument or with str() if not given.

```APIDOC
## csv.writer(csvfile, *, dialect='excel', *, formatter=None, **fmtparams)

### Description
Return a writer object responsible for converting the user's data into delimited strings on the given file-like object. *csvfile* can be any object with a `write()` method. If *csvfile* is a file object, it should be opened with `newline=''`. An optional *dialect* parameter can be given which is used to define a set of parameters specific to a particular CSV dialect. It may be an instance of a subclass of the `Dialect` class or one of the strings returned by the `list_dialects()` function. The other optional *fmtparams* keyword arguments can be given to override individual formatting parameters in the current dialect.

### Method
csv.writer

### Parameters
- **csvfile** (object with write() method) - Required - Any object with a `write()` method. If a file object, it should be opened with `newline=''`.
- **dialect** (str or Dialect subclass) - Optional - Defines a set of parameters specific to a particular CSV dialect. Defaults to 'excel'.
- **formatter** (callable) - Optional - Called as `formatter(index, value)` where *index* is the 0-based position of the field in the row. Must return a string. Used to stringify non-string data before writing.
- **fmtparams** - Optional - Keyword arguments to override individual formatting parameters in the current dialect.

### Response
Returns a writer object. The value `None` is written as the empty string. All other non-string data are stringified before being written with the optional *formatter* argument, or with `str()` if it is not given. Quoting is still determined by the original value.

### Request Example
```python3
import csv
with open('eggs.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=' ',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    spamwriter.writerow(['Spam'] * 5 + ['Baked Beans'])
    spamwriter.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])
```

which writes `eggs.csv` containing:

```text
Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|
```
```

--------------------------------

### csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)

Source: https://github.com/python/cpython/blob/main/Doc/library/csv.rst

Create an object which operates like a regular writer but maps dictionaries onto output rows. The fieldnames parameter is a sequence of keys that identify the order in which values in the dictionary passed to the writerow() method are written to file f. The optional restval parameter specifies the value to be written if the dictionary is missing a key in fieldnames. If the dictionary passed to the writerow() method contains a key not found in fieldnames, the optional extrasaction parameter indicates what action to take. If it is set to 'raise', the default value, a ValueError is raised. If it is set to 'ignore', extra values in the dictionary are ignored. Any other optional or keyword arguments are passed to the underlying writer instance. Note that unlike the DictReader class, the fieldnames parameter of the DictWriter class is not optional. If the argument passed to fieldnames is an iterator, it will be coerced to a list.

```APIDOC
## csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)

### Description
Create an object which operates like a regular writer but maps dictionaries onto output rows. The *fieldnames* parameter is a [`sequence`](collections.abc.md#module-collections.abc) of keys that identify the order in which values in the dictionary passed to the [`writerow()`](#csv.csvwriter.writerow) method are written to file *f*. The optional *restval* parameter specifies the value to be written if the dictionary is missing a key in *fieldnames*. If the dictionary passed to the [`writerow()`](#csv.csvwriter.writerow) method contains a key not found in *fieldnames*, the optional *extrasaction* parameter indicates what action to take. If it is set to `'raise'`, the default value, a [`ValueError`](../builtins/exceptions.md#ValueError) is raised. If it is set to `'ignore'`, extra values in the dictionary are ignored. Any other optional or keyword arguments are passed to the underlying [`writer`](#csv.writer) instance.

Note that unlike the [`DictReader`](#csv.DictReader) class, the *fieldnames* parameter of the [`DictWriter`](#csv.DictWriter) class is not optional.

If the argument passed to *fieldnames* is an iterator, it will be coerced to a [`list`](../builtins/stdtypes.md#list).

### Method
Class

### Endpoint
csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)

### Parameters
- **f** (file object) - Required - The file to write to.
- **fieldnames** (sequence) - Required - A sequence of keys that identify the order of values.
- **restval** (any) - Optional - Value to write if a key is missing. Defaults to ''.
- **extrasaction** (str) - Optional - Action to take if extra keys are present. Defaults to 'raise'.
- **dialect** (str) - Optional - The dialect to use. Defaults to 'excel'.
- ***args** - Additional arguments passed to the underlying writer.
- ****kwds** - Additional keyword arguments passed to the underlying writer.

### Response
- **DictWriter object** - An object that writes dictionaries as rows.

### Example
```python3
import csv

with open('names.csv', 'w', newline='') as csvfile:
    fieldnames = ['first_name', 'last_name']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({'first_name': 'Baked', 'last_name': 'Beans'})
    writer.writerow({'first_name': 'Lovely', 'last_name': 'Spam'})
    writer.writerow({'first_name': 'Wonderful', 'last_name': 'Spam'})
```

which writes `names.csv` containing:

```text
first_name,last_name
Baked,Beans
Lovely,Spam
Wonderful,Spam
```
```

--------------------------------

### csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)

Source: https://github.com/python/cpython/blob/main/Doc/library/csv.rst

Create an object that operates like a regular reader but maps the information in each row to a dict whose keys are given by the optional fieldnames parameter. The fieldnames parameter is a sequence. If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. If fieldnames is provided, they will be used and the first row will be included in the results. Regardless of how the fieldnames are determined, the dictionary preserves their original ordering. If a row has more fields than fieldnames, the remaining data is put in a list and stored with the fieldname specified by restkey (which defaults to None). If a non-blank row has fewer fields than fieldnames, the missing values are filled-in with the value of restval (which defaults to None). All other optional or keyword arguments are passed to the underlying reader instance. If the argument passed to fieldnames is an iterator, it will be coerced to a list.

```APIDOC
## csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)

### Description
Create an object that operates like a regular reader but maps the information in each row to a [`dict`](../builtins/stdtypes.md#dict) whose keys are given by the optional *fieldnames* parameter.

The *fieldnames* parameter is a [sequence](../glossary.md#term-sequence). If *fieldnames* is omitted, the values in the first row of file *f* will be used as the fieldnames and will be omitted from the results. If *fieldnames* is provided, they will be used and the first row will be included in the results. Regardless of how the fieldnames are determined, the dictionary preserves their original ordering.

If a row has more fields than fieldnames, the remaining data is put in a list and stored with the fieldname specified by *restkey* (which defaults to `None`). If a non-blank row has fewer fields than fieldnames, the missing values are filled-in with the value of *restval* (which defaults to `None`).

All other optional or keyword arguments are passed to the underlying [`reader`](#csv.reader) instance.

If the argument passed to *fieldnames* is an iterator, it will be coerced to a [`list`](../builtins/stdtypes.md#list).

### Method
Class

### Endpoint
csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)

### Parameters
- **f** (file object) - Required - The file to read from.
- **fieldnames** (sequence) - Optional - A sequence of keys to use as fieldnames. If omitted, the first row is used.
- **restkey** (str) - Optional - Key to store extra fields. Defaults to None.
- **restval** (any) - Optional - Value to fill missing fields. Defaults to None.
- **dialect** (str) - Optional - The dialect to use. Defaults to 'excel'.
- ***args** - Additional arguments passed to the underlying reader.
- ****kwds** - Additional keyword arguments passed to the underlying reader.

### Response
- **DictReader object** - An object that iterates over rows as dictionaries.

### Example
```python3
>>> import csv
>>> with open('names.csv', newline='') as csvfile:
...     reader = csv.DictReader(csvfile)
...     for row in reader:
...         print(row['first_name'], row['last_name'])
...
Eric Idle
John Cleese

>>> print(row)
{'first_name': 'John', 'last_name': 'Cleese'}
```

where `names.csv` contains:

```text
first_name,last_name
Eric,Idle
John,Cleese
```
```

--------------------------------

### Dialects and formatting parameters > Dialect.quoting

Source: https://github.com/python/cpython/blob/main/Doc/library/csv.rst

Controls when quotes should be generated by the writer and recognised by the
reader.  It can take on any of the [QUOTE_\* constants](#csv-constants)
and defaults to [`QUOTE_MINIMAL`](#csv.QUOTE_MINIMAL) if *quotechar* is not `None`,
and [`QUOTE_NONE`](#csv.QUOTE_NONE) otherwise.
