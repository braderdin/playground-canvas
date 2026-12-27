# playwright — screenshot network intercept

- Category: Web_Scraping_Stealth
- Library ID: /microsoft/playwright-python
- Source: Context7 MCP

### Sync Python: deterministic iframe screenshot stubbed with page.route + route.fulfill

Source: https://github.com/microsoft/playwright-python/blob/main/tests/sync/page/test_page_screenshot.py

Sync-API screenshot test that takes a page screenshot while an iframe (subframe) is present, making the outcome deterministic by intercepting the subframe request with page.route and controlling its response via route.fulfill. This is the iframe + route.fulfill part of the query.

```python
@pytest.mark.usefixtures("skip_firefox_headed")
def test_SS_047_page_screenshot_mask_option_should_work_when_subframe_has_stalled_navigation(
    page: Page, server: Server, sync_gather: Callable[..., List[Any]]
) -> None:
    routes: List[Route] = []
    # Stalling subframe.
    page.route("**/subframe.html", lambda route: routes.append(route))

    page.goto(server.EMPTY_PAGE)

    def screenshot_and_fulfill() -> None:
        # The route is ready.
        while not routes:
            page.wait_for_timeout(10)
        route = routes[0]

        page.screenshot(mask=[page.locator("non-existent")])
        route.fulfill(body="")

    # set_content() is done when the subframe is fulfilled.
    sync_gather(
        lambda: page.set_content("<iframe src='/subframe.html'></iframe>"),
        screenshot_and_fulfill,
    )
```

--------------------------------

### Block all network requests with route abort

Source: https://github.com/microsoft/playwright-python/blob/main/tests/sync/page/test_page_route.py

Shows the mechanism to block the network: page.route("**/*", lambda route: route.abort()) intercepts every request and aborts it, so no resources are loaded over the network. Combining this with a context/page created with java_script_enabled=False and page.screenshot(...) yields a screenshot with JavaScript disabled and network blocked.

```python
def test_RO_019_should_fail_navigation_when_aborting_main_resource(
    page: Page, server: Server, browser_name: str, is_mac: bool, mac_version: int
) -> None:
    page.route("**/*", lambda route: route.abort())
```

--------------------------------

### Filtering/local network request interception (Page.route)

Source: https://github.com/microsoft/playwright-python/blob/main/playwright/_impl/page.py

The Python implementation of local network request filtering: `Page.route(url, handler)` registers a `RouteHandler` for requests matching the URL pattern, updates the interception patterns so matching requests are routed to the handler (which can continue/modify/fulfill/abort), and returns a disposable that removes the route via `unroute` when disposed.

```python
    @api_call(title="Route requests")
    async def route(
        self,
        url: URLMatch,
        handler: "RouteHandlerCallback",
        times: Optional[int],
    ) -> DisposableStub:
        self._routes.insert(
            0,
            RouteHandler(
                self._browser_context._options.get("baseURL"), url, handler, times
            ),
        )
        await self._update_interception_patterns()
        return DisposableStub(lambda: self.unroute(url=url, handler=handler), self)
```

--------------------------------

### Sync Locator.screenshot API

Source: https://github.com/microsoft/playwright-python/blob/main/playwright/sync_api/_generated.py

The generated sync API for locator.screenshot(): captures a screenshot clipped to the element matched by the locator and returns the image bytes ("png" by default), with options such as path, type, quality, mask, animations, scale and style. It blocks on the async impl via self._sync().

```python
    def screenshot(
        self,
        *,
        animations: typing.Optional[Literal["allow", "disabled"]] = None,
        caret: typing.Optional[Literal["hide", "initial"]] = None,
        mask: typing.Optional[typing.Sequence["Locator"]] = None,
        mask_color: typing.Optional[str] = None,
        omit_background: typing.Optional[bool] = None,
        path: typing.Optional[typing.Union[str, pathlib.Path]] = None,
        quality: typing.Optional[int] = None,
        scale: typing.Optional[Literal["css", "device"]] = None,
        style: typing.Optional[str] = None,
        timeout: typing.Optional[typing.Union[float, datetime.timedelta]] = None,
        type: typing.Optional[Literal["jpeg", "png", "webp"]] = None,
    ) -> bytes:
        """Locator.screenshot
        # ...
        """

        return mapping.from_maybe_impl(
            self._sync(
                self._impl_obj.screenshot(
                    animations=animations,
                    caret=caret,
                    mask=mapping.to_impl(mask),
                    mask_color=mask_color,
                    omit_background=omit_background,
                    path=path,
                    quality=quality,
                    scale=scale,
                    style=style,
                    timeout=to_milliseconds(timeout),
                    type=type,
                )
            )
        )
```

--------------------------------

### Take a screenshot with masking via page.screenshot(mask=[locator])

Source: https://github.com/microsoft/playwright-python/blob/main/tests/sync/page/test_page_screenshot.py

Shows taking a screenshot while masking an element: page.screenshot(mask=[...]) covers the matching locator(s) with a colored box (pink by default) so the masked region is hidden in the screenshot.

```python
@pytest.mark.usefixtures("skip_firefox_headed")
def test_SS_046_page_screenshot_mask_option_should_remove_mask_after_screenshot(
    page: Page, server: Server
) -> None:
    page.set_viewport_size({"width": 500, "height": 500})
    page.goto(server.PREFIX + "/grid.html")
    screenshot1 = page.screenshot()
    page.screenshot(mask=[page.locator("div").nth(1)])
    screenshot2 = page.screenshot()
    assert screenshot1 == screenshot2

```
