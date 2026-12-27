# playwright — python async page goto locator wait_for_selector

- Category: Web_Scraping_Stealth
- Library ID: /microsoft/playwright-python
- Source: Context7 MCP

### Async Playwright example: Chromium, page.goto with wait_until="domcontentloaded"

Source: https://github.com/microsoft/playwright-python/blob/main/playwright/async_api/_generated.py

Official async API usage example (from the Frame.wait_for_selector docstring in the generated async API). It shows a complete runnable async program that launches Chromium, calls page.goto(..., wait_until="domcontentloaded"), and then performs a read-only element lookup and attribute read — directly demonstrating the async + Chromium + goto(wait_until="domcontentloaded") pattern from the user's query.

```python
        ```py
        import asyncio
        from playwright.async_api import async_playwright, Playwright

        async def run(playwright: Playwright):
            chromium = playwright.chromium
            browser = await chromium.launch()
            page = await browser.new_page()
            for current_url in [\"https://google.com\", \"https://bbc.com\"]:
                await page.goto(current_url, wait_until=\"domcontentloaded\")
                element = await page.main_frame.wait_for_selector(\"img\")
                print(\"Loaded image: \" + str(await element.get_attribute(\"src\")))
            await browser.close()

        async def main():
            async with async_playwright() as playwright:
                await run(playwright)
        asyncio.run(main())
        ```
```

--------------------------------

### Async Locator.wait_for — waits for an element, returning immediately if it already exists

Source: https://github.com/microsoft/playwright-python/blob/main/playwright/async_api/_generated.py

The async Locator.wait_for method returns immediately if an existing element already satisfies the condition (e.g. already-present result rows), otherwise waits up to the timeout — e.g. `await page.locator(...).filter(has_text=...).wait_for()`.

```python
    async def wait_for(
        self,
        *,
        state: typing.Optional[
            Literal["attached", "detached", "hidden", "visible"]
        ] = None,
        timeout: typing.Optional[typing.Union[float, datetime.timedelta]] = None,
    ) -> None:
        """Locator.wait_for

        Returns when element specified by locator satisfies the `state` option.

        If target element already satisfies the condition, the method returns immediately. Otherwise, waits for up to
        `timeout` milliseconds until the condition is met.

        **Usage**

        ```py
        order_sent = page.locator(\"#order-sent\")
        await order_sent.wait_for()
        ```


```

--------------------------------

### Reading a locator's inner_text after goto (async)

Source: https://github.com/microsoft/playwright-python/blob/main/tests/async/page/test_locator_convenience.py

Async test (test_LO_061 in test_locator_convenience.py) showing the read-only inner_text pattern: navigate with page.goto, create a locator, and read its inner text via await locator.inner_text() (as well as page.inner_text(selector)). This is the exact async API call for extracting the visible text of an element such as the body.

```python
async def test_LO_061_inner_text_should_work(page: Page, server: Server) -> None:
    await page.goto(f"{server.PREFIX}/dom.html")
    locator = page.locator("#inner")
    assert await locator.inner_text() == "Text, more text"
    assert await page.inner_text("#inner") == "Text, more text"
```

--------------------------------

### page/page-wait-for-selector-1

Source: https://github.com/microsoft/playwright-python/blob/main/tests/upstream_not_ported.txt

WA-027      page.waitForSelector({ waitFor }) is an undocumented JS-client option; the Python API has no waitFor keyword.

WA-028      page.waitForSelector({ waitFor: 'visible' }) is an undocumented JS-client option; the Python API has no waitFor keyword.

--------------------------------

### Await a channel call (1.2)

Source: https://github.com/microsoft/playwright-python/blob/main/playwright/_impl/AGENTS.md

Maps a JavaScript await on a channel call to a Python await. Both suspend until the call completes. No mark is needed.

```ts
const response = await this._channel.goto(params);
```

```python
response = await self._channel.goto(url=url, waitUntil=wait_until, referer=referer)
```
