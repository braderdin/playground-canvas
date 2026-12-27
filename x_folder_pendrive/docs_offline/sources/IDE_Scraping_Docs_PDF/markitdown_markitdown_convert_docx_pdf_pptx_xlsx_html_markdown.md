# markitdown — MarkItDown convert docx pdf pptx xlsx html markdown

- Category: IDE_Scraping_Docs_PDF
- Library ID: /microsoft/markitdown
- Source: Context7 MCP

### MarkItDown

Source: https://github.com/microsoft/markitdown/blob/main/README.md

MarkItDown currently supports the conversion from:

- PDF
- PowerPoint
- Word
- Excel
- Images (EXIF metadata and captioning)
- Audio (EXIF metadata and speech transcription)
- HTML
- Text-based formats (CSV, JSON, XML)
- ZIP files (iterates over contents)
- YouTube URLs
- EPubs
- ... and more!

NOTE: Image captioning and speech transcription rely on web-hosted services.

--------------------------------

### Usage > Optional Dependencies

Source: https://github.com/microsoft/markitdown/blob/main/README.md

### Optional Dependencies
MarkItDown has optional dependencies for activating various file formats. Earlier in this document, we installed all optional dependencies with the `[all]` option. However, you can also install them individually for more control. For example:

```bash
pip install 'markitdown[pdf, docx, pptx]'
```

will install only the dependencies for PDF, DOCX, and PPTX files.

At the moment, the following optional dependencies are available:

* `[all]` Installs all optional dependencies
* `[pptx]` Installs dependencies for PowerPoint files
* `[docx]` Installs dependencies for Word files
* `[xlsx]` Installs dependencies for Excel files
* `[xls]` Installs dependencies for older Excel files
* `[pdf]` Installs dependencies for PDF files
* `[outlook]` Installs dependencies for Outlook messages
* `[az-doc-intel]` Installs dependencies for Azure Document Intelligence
* `[az-content-understanding]` Installs dependencies for Azure Content Understanding
* `[audio-transcription]` Installs dependencies for audio transcription of wav and mp3 files
* `[youtube-transcription]` Installs dependencies for fetching YouTube video transcription

--------------------------------

### Python basic usage with MarkItDown

Source: https://github.com/microsoft/markitdown/blob/main/README.md

Converts a file (e.g., test.xlsx) to Markdown using the MarkItDown class. Plugins are disabled by default; set enable_plugins=True to enable them.

```python
from markitdown import MarkItDown

md = MarkItDown(enable_plugins=False) # Set to True to enable plugins
result = md.convert("test.xlsx")
print(result.markdown)
```

--------------------------------

### Convert File with MarkItDown Python API

Source: https://github.com/microsoft/markitdown/blob/main/packages/markitdown/README.md

Uses the Python API to convert a file and print the resulting Markdown.

```python
from markitdown import MarkItDown

md = MarkItDown()
result = md.convert("test.xlsx")
print(result.markdown)
```

--------------------------------

### HTML/HTM parsed in-memory and converted to Markdown text

Source: https://github.com/microsoft/markitdown/blob/main/packages/markitdown/src/markitdown/converters/_html_converter.py

HtmlConverter reads the HTML stream with BeautifulSoup's built-in html.parser and converts the parsed DOM directly to Markdown text via _CustomMarkdownify (a markdownify-based converter); the result is returned as a DocumentConverterResult, confirming .html/.htm files are converted straight to Markdown without rendering any page images.

```python
        # Parse the stream
        encoding = "utf-8" if stream_info.charset is None else stream_info.charset
        soup = BeautifulSoup(file_stream, "html.parser", from_encoding=encoding)

        # Remove javascript and style blocks
        for script in soup(["script", "style"]):
            script.extract()

        # Print only the main content
        body_elm = soup.find("body")
        webpage_text = ""
        try:
            if body_elm:
                webpage_text = _CustomMarkdownify(**kwargs).convert_soup(body_elm)
            else:
                webpage_text = _CustomMarkdownify(**kwargs).convert_soup(soup)
```
