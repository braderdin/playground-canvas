# pandoc — convert markdown docx pdf html options

- Category: Documents_PDF_Office_Pandoc
- Library ID: /jgm/pandoc
- Source: Context7 MCP

### Convert markdown to HTML with pandoc

Source: https://github.com/jgm/pandoc/blob/main/doc/getting-started.md

Converts test1.md to a standalone HTML file. The -s option creates a full document with header and footer, and -o specifies the output file. The -f and -t options are optional because markdown to HTML is the default.

```bash
pandoc test1.md -f markdown -t html -s -o test1.html
```

--------------------------------

### Convert markdown to PDF with pandoc

Source: https://github.com/jgm/pandoc/blob/main/doc/getting-started.md

Converts test1.md to a PDF. Requires LaTeX to be installed (e.g., MacTeX, MiKTeX, or texlive).

```bash
pandoc test1.md -s -o test1.pdf
```

--------------------------------

### Step 6: Converting a file

Source: https://github.com/jgm/pandoc/blob/main/doc/getting-started.md

To convert it to HTML, use this command:

    pandoc test1.md -f markdown -t html -s -o test1.html

The filename `test1.md` tells pandoc which file to convert.
The `-s` option says to create a "standalone" file, with a header
and footer, not just a fragment.  And the `-o test1.html` says
to put the output in the file `test1.html`.  Note that we could
have omitted `-f markdown` and `-t html`, since the default
is to convert from markdown to HTML, but it doesn't hurt to
include them.

--------------------------------

### Specifying formats

Source: https://github.com/jgm/pandoc/blob/main/MANUAL.txt

The format of the input and output can be specified explicitly using
command-line options.  The input format can be specified using the
`-f/--from` option, the output format using the `-t/--to` option.
Thus, to convert `hello.txt` from Markdown to LaTeX, you could type:

    pandoc -f markdown -t latex hello.txt

To convert `hello.html` from HTML to Markdown:

    pandoc -f html -t markdown hello.html

Supported input and output formats are listed below under [Options]
(see `-f` for input formats and `-t` for output formats).  You
can also use `pandoc --list-input-formats` and
`pandoc --list-output-formats` to print lists of supported
formats.

If the input or output format is not specified explicitly, pandoc
will attempt to guess it from the extensions of the filenames.
Thus, for example,

    pandoc -o hello.tex hello.txt

will convert `hello.txt` from Markdown to LaTeX.  If no output file
is specified (so that output goes to *stdout*), or if the output file's
extension is unknown, the output format will default to HTML.
If no input file is specified (so that input comes from *stdin*), or
if the input files' extensions are unknown, the input format will
be assumed to be Markdown.

--------------------------------

### Convert Chinese Markdown to PDF with xelatex

Source: https://github.com/jgm/pandoc/blob/main/doc/faqs.md

Generates a PDF from a Markdown document containing Chinese characters by using xelatex as the PDF engine and specifying a font with Chinese glyphs. The default pdflatex does not handle Chinese characters.

```bash
pandoc -o c.pdf --pdf-engine=xelatex -V mainfont='Adobe Ming Std'
```
