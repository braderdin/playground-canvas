# charset-normalizer — from_bytes from_path detect encoding best

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /jawah/charset_normalizer
- Source: Context7 MCP

### Use from_bytes and from_path for detection

Source: https://github.com/jawah/charset_normalizer/blob/master/docs/user/getstarted.rst

Shows the new API for detecting and decoding character encodings from bytes or a file path, printing the best match.

```default
from charset_normalizer import from_bytes, from_path

# This is going to print out your sequence once properly decoded
print(
    str(
        from_bytes(
            my_byte_str
        ).best()
    )
)

# You could also want the same from a file
print(
    str(
        from_path(
            './data/sample.1.ar.srt'
        ).best()
    )
)
```

--------------------------------

### Basic Usage > The new way

Source: https://github.com/jawah/charset_normalizer/blob/master/docs/user/getstarted.rst

You may want to get right to it.

```default
from charset_normalizer import from_bytes, from_path

# This is going to print out your sequence once properly decoded
print(
    str(
        from_bytes(
            my_byte_str
        ).best()
    )
)

# You could also want the same from a file
print(
    str(
        from_path(
            './data/sample.1.ar.srt'
        ).best()
    )
)
```

--------------------------------

### Print normalized text with from_path

Source: https://github.com/jawah/charset_normalizer/blob/master/README.md

Use the from_path function to detect encoding and print the best normalized text.

```python
from charset_normalizer import from_path

results = from_path('./my_subtitle.srt')

print(str(results.best()))
```

--------------------------------

### Handle from_bytes result with .best()

Source: https://github.com/jawah/charset_normalizer/blob/master/docs/user/handling_result.rst

Assign the return value of from_bytes().best() to a variable to access the CharsetMatch object. The example encodes a string in cp1251 and prints the detected encoding, which is cp1251.

```python
my_byte_str = 'Bсеки човек има право на образование.'.encode('cp1251')

# Assign return value so we can fully exploit result
result = from_bytes(
    my_byte_str
).best()

print(result.encoding)  # cp1251
```

--------------------------------

### Basic usage of CharsetNormalizerMatches.from_bytes

Source: https://github.com/jawah/charset_normalizer/wiki/2)-Handling-CharsetNormalizerMatches

Shows how to use CharsetNormalizerMatches.from_bytes to detect the encoding of a byte string and access the best match. The results object behaves like a list; use best().first() for the top match or iterate over best() to get all matches. The example encodes a French string with cp1252 to demonstrate detection.

```python
from charset_normalizer.normalizer import CharsetNormalizerMatches as CnM

my_byte_str = 'Bonjour, je suis à la recherche d\'une aide sur les étoiles'.encode('cp1252')

results = CnM.from_bytes(my_byte_str)

print('We have {} result(s)'.format(len(results)))

# Going to best result immediatly
print(
    results.best().first()
)

# Iterate on best results
for el in results.best():
    print(el)
```
