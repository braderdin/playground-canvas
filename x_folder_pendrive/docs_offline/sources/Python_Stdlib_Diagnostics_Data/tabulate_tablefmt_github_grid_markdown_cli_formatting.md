# tabulate — tablefmt github grid markdown cli formatting

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /astanin/python-tabulate
- Source: Context7 MCP

### github table format

Source: https://github.com/astanin/python-tabulate/blob/master/README.md

Follows GitHub flavored Markdown conventions. Corresponds to the pipe format with the same alignment colons.

```pycon
>>> print(tabulate(table, headers, tablefmt="github"))
| item   |   qty |
|:-------|------:|
| spam   |    42 |
| eggs   |   451 |
| bacon  |     0 |

```

--------------------------------

### grid table format

Source: https://github.com/astanin/python-tabulate/blob/master/README.md

Like tables formatted by Emacs' table.el package. Corresponds to grid_tables in Pandoc Markdown extensions.

```pycon
>>> print(tabulate(table, headers, tablefmt="grid"))
+--------+-------+
| item   |   qty |
+========+=======+
| spam   |    42 |
+--------+-------+
| eggs   |   451 |
+--------+-------+
| bacon  |     0 |
+--------+-------+

```

--------------------------------

### CSV file with output format and file

Source: https://github.com/astanin/python-tabulate/blob/master/_autodocs/api-reference/cli.md

Convert a CSV file to a GitHub-flavored Markdown table, using the first row as headers, and write the result to table.md.

```shell
$ tabulate -r csv --headers firstrow -f github -o table.md people.csv
```

--------------------------------

### Output formats — `tabulate_formats` and the format registry > Format catalog

Source: https://github.com/astanin/python-tabulate/blob/master/_autodocs/api-reference/formats.md

| tablefmt name | Family | Lines between rows | Notes |
|---|---|---|---|
| `plain` | plain text | none | no pseudographics; columns separated by two spaces |
| `simple` | plain text | none | Pandoc `simple_tables`-style; default |
| `github` / `pipe` | markdown | none | PHP Markdown Extra / Pandoc pipe tables; escaped `\|`; alignment colons in separator |
| `orgtbl` | markdown | `|-+-|` | Emacs org-mode tables; no colons, `+` intersections |
| `jira` | markdown | none | Jira markup; header cells prefixed `\|\|` |
| `presto` | plain text | `-+-` under header | Presto CLI style |
| `grid` | box drawing | full grid | Emacs table.el / Pandoc grid_tables |
| `simple_grid` | box drawing | full grid | single-line box drawing `┌─┬┐` |
| `rounded_grid` | box drawing | full grid | single-line with rounded corners `╭─┬╮` |
| `heavy_grid` | box drawing | full grid | heavy (thick) lines `┏━┳┓` |
| `mixed_grid` | box drawing | full grid | mixed light/heavy lines `┍━┯┑` |
| `double_grid` | box drawing | full grid | double lines `╔═╦╗` |
| `fancy_grid` | box drawing | full grid | mixed single/double `╒═╤╕` + `─┼─` between rows |
| `colon_grid` | box drawing | full grid | colons in the header separator encode alignment; data forced left-aligned |
| `outline` | box drawing | none | grid-style border without between-row lines |
| `simple_outline` | box drawing | none | as `simple_grid` minus between-row lines |
| `rounded_outline` | box drawing | none | as `rounded_grid` minus between-row lines |
| `heavy_outline` | box drawing | none | as `heavy_grid` minus between-row lines |
| `mixed_outline` | box drawing | none | as `mixed_grid` minus between-row lines |
| `double_outline` | box drawing | none | as `double_grid` minus between-row lines |
| `fancy_outline` | box drawing | none | as `fancy_grid` minus between-row lines |
| `pretty` | plain text | none | PrettyTable-style; center-aligned, no number parsing, zero padding |
| `psql` | plain text | `|--+--|` under header | PostgreSQL CLI style |
| `rst` | reStructuredText | `====` | simple reST tables; empty first cells escaped as `..` |
| `mediawiki` | wiki markup | `|-` | `{| class="wikitable" ...` with style attributes per cell |
| `moinmoin` | wiki markup | none | `\|\|`-separated MoinMoin cells; headers bolded with `'''` |
| `html` | markup | none | `<table>`/`<thead>`/`<tbody>`; cell content `html.escape`d; returns `JupyterHTMLStr`; always emits `text-align: left` style |
| `unsafehtml` | markup | none | as `html` but cells are **not** escaped |
| `latex` | LaTeX | `\hline` | `tabular` environment; cells escaped with `LATEX_ESCAPE_RULES` |
| `latex_raw` | LaTeX | `\hline` | no escaping; raw LaTeX commands allowed in cells |
| `latex_booktabs` | LaTeX | `\toprule`/`\midrule`/`\bottomrule` | requires the `booktabs` LaTeX package |
| `latex_longtable` | LaTeX | `\hline`; `\endhead` after header | `longtable` environment for multi-page tables |
| `tsv` | plain text | none | tab-separated, no padding |
| `textile` | Textile | none | `\|_. ` header cells; `>.`/`=.`/`<.` alignment markers |
| `asciidoc` | AsciiDoc | none | `[cols="...",options="header"]` + `\|====` block |

--------------------------------

### Output formats — `tabulate_formats` and the format registry > Format catalog

Source: https://github.com/astanin/python-tabulate/blob/master/_autodocs/api-reference/formats.md

Each format is a `TableFormat` entry in `_table_formats` (`tabulate/__init__.py:352`). The `"github"` alias is registered after the dict literal: `_table_formats["github"] = _table_formats["pipe"]` (`tabulate/__init__.py:712`) — GitHub-flavored Markdown with alignment colons in the separator row.
