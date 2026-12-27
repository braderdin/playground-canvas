# markdownify — convert html to markdown strip heading style

- Category: Documents_PDF_Office_Pandoc
- Library ID: /matthewwithanm/python-markdownify
- Source: Context7 MCP

### markdownify()

Source: https://github.com/matthewwithanm/python-markdownify/blob/develop/README.rst

Converts HTML to Markdown. Accepts an HTML string and optional parameters to customize conversion.

```APIDOC
## markdownify()

### Description
Converts HTML to Markdown. Accepts an HTML string and optional parameters to customize conversion.

### Method
Function

### Signature
`markdownify(html, **options)`

### Parameters
- **html** (str) - Required - The HTML string to convert.
- **strip** (list) - Optional - A list of tags to strip. Cannot be used with `convert`.
- **convert** (list) - Optional - A list of tags to convert. Cannot be used with `strip`.
- **autolinks** (bool) - Optional - Whether to use automatic link style when `a` tag contents match href. Defaults to `True`.
- **default_title** (bool) - Optional - Enable setting title of a link to its href if no title is given. Defaults to `False`.
- **heading_style** (str) - Optional - Defines how headings are converted. Accepted values: `ATX`, `ATX_CLOSED`, `SETEXT`, `UNDERLINED`. Defaults to `UNDERLINED`.
- **bullets** (iterable) - Optional - Iterable of bullet styles. Defaults to `'*+-'`.
- **strong_em_symbol** (str) - Optional - Symbol for strong/emphasized text. `ASTERISK` (default) or `UNDERSCORE`.
- **sub_symbol** (str) - Optional - Characters surrounding `<sub>` text. Defaults to empty string.
- **sup_symbol** (str) - Optional - Characters surrounding `<sup>` text. Defaults to empty string.
- **newline_style** (str) - Optional - Style for linebreaks. `SPACES` (default) or `BACKSLASH`.
- **code_language** (str) - Optional - Language assumed for all `<pre>` sections. Defaults to `''`.
- **code_language_callback** (callable) - Optional - Callback to extract code language from `pre` tag. Defaults to `None`.
- **escape_asterisks** (bool) - Optional - Whether to escape `*` to `\*`. Defaults to `True`.
- **escape_underscores** (bool) - Optional - Whether to escape `_` to `\_`. Defaults to `True`.
- **escape_misc** (bool) - Optional - Whether to escape miscellaneous punctuation. Defaults to `False`.

### Example
```python
from markdownify import markdownify as md
md('<b>Yay</b> <a href="http://github.com">GitHub</a>')
# > '**Yay** [GitHub](http://github.com)'
```

### Returns
- **str** - The converted Markdown string.
```

--------------------------------

### Options

Source: https://github.com/matthewwithanm/python-markdownify/blob/develop/README.rst

Options
=======

Markdownify supports the following options:

strip
  A list of tags to strip. This option can't be used with the
  ``convert`` option.

convert
  A list of tags to convert. This option can't be used with the
  ``strip`` option.

autolinks
  A boolean indicating whether the "automatic link" style should be used when
  a ``a`` tag's contents match its href. Defaults to ``True``.

default_title
  A boolean to enable setting the title of a link to its href, if no title is
  given. Defaults to ``False``.

heading_style
  Defines how headings should be converted. Accepted values are ``ATX``,
  ``ATX_CLOSED``, ``SETEXT``, and ``UNDERLINED`` (which is an alias for
  ``SETEXT``). Defaults to ``UNDERLINED``.

bullets
  An iterable (string, list, or tuple) of bullet styles to be used. If the
  iterable only contains one item, it will be used regardless of how deeply
  lists are nested. Otherwise, the bullet will alternate based on nesting
  level. Defaults to ``'*+-'``.

strong_em_symbol
  In markdown, both ``*`` and ``_`` are used to encode **strong** or
  *emphasized* texts. Either of these symbols can be chosen by the options
  ``ASTERISK`` (default) or ``UNDERSCORE`` respectively.

sub_symbol, sup_symbol
  Define the chars that surround ``<sub>`` and ``<sup>`` text. Defaults to an
  empty string, because this is non-standard behavior. Could be something like
  ``~`` and ``^`` to result in ``~sub~`` and ``^sup^``.  If the value starts
  with ``<`` and ends with ``>``, it is treated as an HTML tag and a ``/`` is
  inserted after the ``<`` in the string used after the text; this allows
  specifying ``<sub>`` to use raw HTML in the output for subscripts, for
  example.

newline_style
  Defines the style of marking linebreaks (``<br>``) in markdown. The default
  value ``SPACES`` of this option will adopt the usual two spaces and a newline,
  while ``BACKSLASH`` will convert a linebreak to ``\n`` (a backslash and a
  newline). While the latter convention is non-standard, it is commonly
  preferred and supported by a lot of interpreters.

code_language
  Defines the language that should be assumed for all ``<pre>`` sections.
  Useful, if all code on a page is in the same programming language and
  should be annotated with `````python`` or similar.
  Defaults to ``''`` (empty string) and can be any string.

code_language_callback
  When the HTML code contains ``pre`` tags that in some way provide the code
  language, for example as class, this callback can be used to extract the
  language from the tag and prefix it to the converted ``pre`` tag.
  The callback gets one single argument, a BeautifulSoup object, and returns
  a string containing the code language, or ``None``.
  An example to use the class name as code language could be::

    def callback(el):
        return el['class'][0] if el.has_attr('class') else None

  Defaults to ``None``.

escape_asterisks
  If set to ``False``, do not escape ``*`` to ``\*`` in text.
  Defaults to ``True``.

escape_underscores
  If set to ``False``, do not escape ``_`` to ``\_`` in text.
  Defaults to ``True``.

escape_misc
  If set to ``True``, escape miscellaneous punctuation characters
  that sometimes have Markdown significance in text.
  Defaults to ``False``.

--------------------------------

### Types and option constants > Option value constants

Source: https://github.com/matthewwithanm/python-markdownify

All defined in `markdownify/__init__.py`. They are plain `str` values except
`ASTERISK` and `UNDERSCORE`, which are single-character strings.

| Name | Type | Value | Meaning | Accepted by |
|------|------|-------|---------|-------------|
| `ATX` | `str` | `'atx'` | ATX heading style: `# text` | `heading_style` |
| `ATX_CLOSED` | `str` | `'atx_closed'` | Closed ATX heading style: `# text #` | `heading_style` |
| `UNDERLINED` | `str` | `'underlined'` | Setext heading style: underlined `h1`/`h2` | `heading_style` |
| `SETEXT` | `str` | `UNDERLINED` (`'underlined'`) | Alias of `UNDERLINED` | `heading_style` |
| `SPACES` | `str` | `'spaces'` | `<br>` becomes two spaces + newline | `newline_style` |
| `BACKSLASH` | `str` | `'backslash'` | `<br>` becomes `\` + newline | `newline_style` |
| `ASTERISK` | `str` | `'*'` | Use `*` for strong/emphasis | `strong_em_symbol` |
| `UNDERSCORE` | `str` | `'_'` | Use `_` for strong/emphasis | `strong_em_symbol` |
| `LSTRIP` | `str` | `'lstrip'` | Strip leading separation newlines | `strip_document` |
| `RSTRIP` | `str` | `'rstrip'` | Strip trailing separation newlines | `strip_document` |
| `STRIP` | `str` | `'strip'` | Strip both leading and trailing newlines | `strip_document`, `strip_pre` |
| `STRIP_ONE` | `str` | `'strip_one'` | Strip one leading and one trailing newline | `strip_pre` |

--------------------------------

### MarkdownConverter.convert_hN

Source: https://github.com/matthewwithanm/python-markdownify

### `MarkdownConverter.convert_hN`

Description: converts `<hN>` headings, where N is any integer. Heading depth
is clamped to 1–6. With `heading_style` `UNDERLINED` (setext) and n ≤ 2,
uses `underline()` (`=` for h1, `-` for h2); otherwise renders ATX `#`-prefix
style with `n` hashes, using `# text #` for `ATX_CLOSED`.

--------------------------------

### Convert with ATX headings, bullets, and code language

Source: https://github.com/matthewwithanm/python-markdownify

Converts a file using ATX heading style, '*' for bullets, and adds a 'python' language tag to all <pre> blocks. The --heading-style flag accepts only atx, atx_closed, or underlined; invalid values cause an argparse error before conversion.

```bash
markdownify --heading-style atx -b '*' --code-language python page.html
```
