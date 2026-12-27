# yara — rules strings condition match python scan

- Category: IDE_Network_Security_VPN
- Library ID: /virustotal/yara-python
- Source: Context7 MCP

### Basic file scan with Rules.match()

Source: https://github.com/virustotal/yara-python

Compiles a simple rule and scans a file, printing rule name, tags, metadata, and string match instances. The scan releases the GIL and builds Match objects via yara_callback.

```python
import yara

rules = yara.compile(source='rule r { strings: $a = "abc" condition: $a }')
matches = rules.match(filepath='/tmp/sample.bin')
for m in matches:
    print(m.rule, m.tags, m.meta)
    for s in m.strings:
        for inst in s.instances:
            print(s.identifier, inst.offset, inst.matched_data)
```

--------------------------------

### Compile and match a YARA rule in Python

Source: https://github.com/virustotal/yara-python/blob/master/README.rst

Shows a minimal interactive Python session using yara-python: compile a rule from a source string, match it against data, and inspect the match results including rule name, tags, and string instances with offset and matched length.

```python
>>> import yara
>>> rule = yara.compile(source='rule foo: bar {strings: $a = "lmn" condition: $a}')
>>> matches = rule.match(data='abcdefgjiklmnoprstuvwxyz')
>>> print(matches)
[foo]
>>> print(matches[0].rule)
foo
>>> print(matches[0].tags)
['bar']
>>> print(matches[0].strings)
[$a]
>>> print(matches[0].strings[0].identifier)
$a
>>> print(matches[0].strings[0].instances)
[lmn]
>>> print(matches[0].strings[0].instances[0].offset)
10
>>> print(matches[0].strings[0].instances[0].matched_length)
3
```

--------------------------------

### Rules.match(...)

Source: https://github.com/virustotal/yara-python

**Examples**

```python
import yara

rules = yara.compile(source='rule r { strings: $a = "abc" condition: $a }')
matches = rules.match(filepath='/tmp/sample.bin')
for m in matches:
    print(m.rule, m.tags, m.meta)
    for s in m.strings:
        for inst in s.instances:
            print(s.identifier, inst.offset, inst.matched_data)
```

--------------------------------

### yara-python

Source: https://github.com/virustotal/yara-python/blob/master/README.rst

With this library you can use `YARA <https://github.com/VirusTotal/yara>`_ from your Python programs. It covers all YARA's features, from compiling, saving and loading rules to scanning files, strings and processes.

Here it goes a little example:

.. code-block:: python

    >>> import yara
    >>> rule = yara.compile(source='rule foo: bar {strings: $a = "lmn" condition: $a}')
    >>> matches = rule.match(data='abcdefgjiklmnoprstuvwxyz')
    >>> print(matches)
    [foo]
    >>> print(matches[0].rule)
    foo
    >>> print(matches[0].tags)
    ['bar']
    >>> print(matches[0].strings)
    [$a]
    >>> print(matches[0].strings[0].identifier)
    $a
    >>> print(matches[0].strings[0].instances)
    [lmn]
    >>> print(matches[0].strings[0].instances[0].offset)
    10
    >>> print(matches[0].strings[0].instances[0].matched_length)
    3

--------------------------------

### Accessing Match attributes and string instances

Source: https://github.com/virustotal/yara-python

Shows how to retrieve rule name, namespace, tags, metadata, and iterate over matched strings and their instances after calling Rules.match().

```python
import yara

rules = yara.compile(source='rule foo: bar {meta: k = "v" strings: $a = "lmn" condition: $a}')
m = rules.match(data='abcdefgjiklmnoprstuvwxyz')[0]

print(m.rule)        # foo
print(m.namespace)   # default
print(m.tags)        # ['bar']
print(m.meta)        # {'k': 'v'}
for s in m.strings:            # list of StringMatch
    for inst in s.instances:   # list of StringMatchInstance
        print(s.identifier, inst.offset, inst.matched_data, inst.matched_length)
```
