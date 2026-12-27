# httpx-sse — connect_sse aconnect_sse iter_sse eventsource

- Category: IDE_Scraping_Docs_PDF
- Library ID: /encode/httpx
- Source: Context7 MCP

### Third Party Packages > Plugins > httpx-sse

Source: https://github.com/encode/httpx/blob/master/docs/third_party_packages.md

[GitHub](https://github.com/florimondmanca/httpx-sse)

Allows consuming Server-Sent Events (SSE) with HTTPX.

--------------------------------

### aiter_text/aiter_lines: async streaming text and line iterators

Source: https://github.com/encode/httpx/blob/master/httpx/_models.py

The async line iterator (typically used to consume SSE streams) decodes streamed byte chunks with TextDecoder using `self.encoding or 'utf-8'`, then yields complete lines via LineDecoder, flushing any buffered partial line on completion.

```python
    async def aiter_text(
        self, chunk_size: int | None = None
    ) -> typing.AsyncIterator[str]:
        """
        A str-iterator over the decoded response content
        that handles both gzip, deflate, etc but also detects the content's
        string encoding.
        """
        decoder = TextDecoder(encoding=self.encoding or "utf-8")
        chunker = TextChunker(chunk_size=chunk_size)
        with request_context(request=self._request):
            async for byte_content in self.aiter_bytes():
                text_content = decoder.decode(byte_content)
                for chunk in chunker.decode(text_content):
                    yield chunk
            text_content = decoder.flush()
            for chunk in chunker.decode(text_content):
                yield chunk  # pragma: no cover
            for chunk in chunker.flush():
                yield chunk

    async def aiter_lines(self) -> typing.AsyncIterator[str]:
        decoder = LineDecoder()
        with request_context(request=self._request):
            async for text in self.aiter_text():
                for line in decoder.decode(text):
                    yield line
            for line in decoder.flush():
                yield line
```

--------------------------------

### Streaming text line by line with iter_lines

Source: https://github.com/encode/httpx/blob/master/docs/quickstart.md

Streams text content line by line. HTTPX normalises all line endings to '\n'.

```pycon
>>> with httpx.stream("GET", "https://www.example.com") as r:
...     for line in r.iter_lines():
...         print(line)
```
